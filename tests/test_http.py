"""Exercise real HTTP, PRG and a disposable file database without third-party test clients."""

import os
import sqlite3
from multiprocessing import get_context
import tempfile
import time
import unittest
from http.client import HTTPConnection
from pathlib import Path
from urllib.parse import urlencode


def serve(db, port):
    import uvicorn

    os.environ["DEVLOG_DB"] = str(db)
    uvicorn.run("app.main:app", host="127.0.0.1", port=port, log_level="warning")


VALID = dict(
    title="첫 기록", content="본문 <script>alert(1)</script>", category="Python"
)


class HttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.db = Path(temp.name) / "test.db"
        cls.start()

    @classmethod
    def start(cls):
        import socket

        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            cls.port = s.getsockname()[1]
        proc = get_context("spawn").Process(target=serve, args=(cls.db, cls.port))
        proc.start()
        cls.process = proc
        cls.addClassCleanup(proc.join, 10)
        cls.addClassCleanup(proc.terminate)
        for _ in range(300):
            if proc.exitcode is not None:
                raise RuntimeError("server exited")
            try:
                if cls.http("/")[0] == 200:
                    return
            except OSError:
                pass
            time.sleep(0.1)
        raise RuntimeError("server startup timed out")

    @classmethod
    def http(cls, path, form=None):
        conn = HTTPConnection("127.0.0.1", cls.port, timeout=10)
        try:
            if form is None:
                conn.request("GET", path)
            else:
                conn.request(
                    "POST",
                    path,
                    urlencode(form),
                    {"Content-Type": "application/x-www-form-urlencoded"},
                )
            r = conn.getresponse()
            return r.status, r.getheader("Location"), r.read().decode()
        finally:
            conn.close()

    def sql(self, query):
        db = sqlite3.connect(self.db)
        try:
            rows = db.execute(query).fetchall()
            db.commit()
            return rows
        finally:
            db.close()

    def setUp(self):
        self.sql("DELETE FROM posts")

    def add(self, **changes):
        code, loc, _ = self.http("/posts", dict(VALID, **changes))
        self.assertEqual(code, 303)
        return loc.split("?")[0]

    def test_home_links(self):
        body = self.http("/")[2]
        for url in ('"/posts"', '"/posts/new"'):
            self.assertIn(url, body)

    def test_empty(self):
        self.assertIn("아직 기록", self.http("/posts")[2])

    def test_new_form(self):
        self.assertIn('method="post"', self.http("/posts/new")[2])

    def test_create_refresh(self):
        url = self.add()
        for _ in range(2):
            self.assertIn("첫 기록", self.http(url)[2])
        self.assertEqual(self.sql("SELECT title FROM posts"), [("첫 기록",)])

    def test_escape(self):
        self.assertIn("&lt;script&gt;", self.http(self.add())[2])

    def test_edit_form(self):
        self.assertIn('value="첫 기록"', self.http(self.add() + "/edit")[2])

    def test_update(self):
        url = self.add()
        code, loc, _ = self.http(url + "/edit", dict(VALID, title="변경"))
        self.assertEqual(code, 303)
        self.assertIn("변경", self.http(loc)[2])

    def test_delete(self):
        url = self.add()
        code, loc, _ = self.http(url + "/delete", {})
        self.assertEqual(code, 303)
        self.assertEqual(self.http(loc)[0], 200)
        self.assertEqual(self.http(url)[0], 404)

    def test_no_delete_via_get(self):
        url = self.add()
        self.assertEqual(self.http(url + "/delete")[0], 405)
        self.assertEqual(self.http(url)[0], 200)

    def test_missing_detail(self):
        self.assertIn("찾을 수 없습니다", self.http("/posts/77")[2])

    def test_missing_edit(self):
        self.assertEqual(self.http("/posts/77/edit", VALID)[0], 404)

    def test_missing_delete(self):
        self.assertEqual(self.http("/posts/77/delete", {})[0], 404)

    def test_huge_id(self):
        self.assertEqual(self.http("/posts/999999999999999999999")[0], 404)

    def test_title_limit(self):
        self.add(title="가" * 100)
        self.assertEqual(self.http("/posts", dict(VALID, title="가" * 101))[0], 422)

    def test_blank_title(self):
        self.assertEqual(self.http("/posts", dict(VALID, title="  "))[0], 422)

    def test_empty_body(self):
        self.assertEqual(self.http("/posts", dict(VALID, content=""))[0], 422)

    def test_unknown_category(self):
        self.assertEqual(self.http("/posts", dict(VALID, category="unknown"))[0], 422)

    def test_required(self):
        self.assertEqual(self.http("/posts", {})[0], 422)
        self.assertFalse(self.sql("SELECT * FROM posts"))

    def test_invalid_update_preserves_fields(self):
        url = self.add()
        code, _, body = self.http(url + "/edit", dict(VALID, title="임시", content=" "))
        self.assertEqual(code, 422)
        self.assertIn("임시", body)
        self.assertIn("첫 기록", self.http(url)[2])

    def test_rollback(self):
        url = self.add()
        self.sql(
            "CREATE TRIGGER fail BEFORE UPDATE ON posts BEGIN SELECT RAISE(ABORT,'test'); END"
        )
        try:
            self.assertEqual(
                self.http(url + "/edit", dict(VALID, title="변경"))[0], 503
            )
            self.assertIn("첫 기록", self.http(url)[2])
        finally:
            self.sql("DROP TRIGGER fail")

    def test_title_query(self):
        self.add(title="hello world")
        self.assertIn("hello world", self.http("/posts?q=HELLO")[2])

    def test_content_query(self):
        self.add()
        self.assertIn("첫 기록", self.http("/posts?q=alert")[2])

    def test_literal_wildcards(self):
        self.add()
        self.assertNotIn("첫 기록", self.http("/posts?q=%25")[2])

    def test_combined_filter(self):
        self.add()
        self.add(category="Git", title="깃")
        body = self.http("/posts?category=Git&q=alert")[2]
        self.assertIn("깃", body)
        self.assertNotIn("첫 기록", body)

    def test_order_and_pages(self):
        for i in range(11):
            self.add(title=f"note-{i:02}")
        body = self.http("/posts?q=note&category=Python")[2]
        self.assertLess(body.index("note-10"), body.index("note-01"))
        self.assertNotIn("note-00", body)
        self.assertIn("page=2", body)
        self.assertIn("note-00", self.http("/posts?page=2")[2])

    def test_restart(self):
        url = self.add()
        self.process.terminate()
        self.process.join(10)
        self.start()
        self.assertIn("첫 기록", self.http(url)[2])
