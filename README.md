<p align="center"><img src="app/static/logo.svg" width="80" alt="DevLog"></p>

<h1 align="center">DevLog</h1>

<p align="center">
  <strong>오늘 배운 개념과 문제를 해결한 과정을 한곳에 기록하는 개발 노트</strong><br>
  제목과 본문으로 검색하고, 카테고리별로 지난 기록을 다시 읽어보세요.<br>
  <sub>Codyssey · AI/SW 기초 · 데이터베이스와 백엔드</sub>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python_3.10+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Jinja2-B41717?style=flat-square&logo=jinja&logoColor=white" alt="Jinja2">
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy">
  <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
</p>

<p align="center">
<a href="#서비스-소개">서비스 소개</a> · <a href="#화면">화면</a> · <a href="#실행-방법">실행 방법</a> · <a href="#실행-결과">실행 결과</a> · <a href="#시스템-아키텍처">시스템 아키텍처</a> · <a href="#데이터베이스와-orm">ORM</a> · <a href="#ssr에서-rest-api로-전환한다면">REST 전환</a> · <a href="#검증">검증</a> · <a href="#트러블슈팅">트러블슈팅</a>
</p>

---

## 서비스 소개

개발 중 만난 오류는 한 줄로 검색해도 당시의 해결 과정까지 기억하기 어렵습니다. DevLog에서는 증상과 해결 방법을 글로 남기고, 나중에 기억나는 단어나 기술 분야로 찾을 수 있습니다.

| 기능 | 사용 방법 |
| :--- | :--- |
| 기록 작성 | 제목과 본문을 입력하고 7개 카테고리 중 하나를 선택합니다. |
| 탐색 | 홈에서 최근 5건을, 전체 기록에서 최신순으로 한 페이지에 10건씩 읽습니다. |
| 검색 | 제목·본문 검색과 카테고리 필터를 함께 적용합니다. 페이지를 이동해도 조건이 유지됩니다. |
| 수정·삭제 | 상세에서 수정하거나 삭제 확인 창을 엽니다. 삭제 전에 취소할 수 있습니다. |
| 입력 검증 | 공백, 100자를 초과한 제목, 미등록 카테고리를 거부합니다. 오류가 있을 때 작성한 내용을 유지합니다. |

## 화면

![최근 학습 기록이 보이는 홈](docs/screenshots/home.png)

<table>
<tr><th>전체 기록</th><th>상세</th></tr>
<tr><td width="50%"><img src="docs/screenshots/list.png" alt="검색과 카테고리 필터"></td><td><img src="docs/screenshots/detail.png" alt="기록을 읽고 수정하거나 삭제하는 화면"></td></tr>
<tr><th>새 기록 작성</th><th>수정</th></tr>
<tr><td><img src="docs/screenshots/new.png" alt="작성 폼"></td><td><img src="docs/screenshots/form.png" alt="기존 기록이 채워진 수정 폼"></td></tr>
</table>

<details><summary>모바일 화면 보기</summary>
<img src="docs/screenshots/mobile.png" width="320" alt="390px 모바일 홈">
</details>

## 실행 방법

Python 3.10 이상과 Git이 필요합니다.

```sh
git clone https://github.com/wp230/fastapi-board.git
cd fastapi-board
python -m venv .venv
```

| 환경 | 가상환경 활성화 명령 |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| macOS · Linux (Bash, Zsh) | `source .venv/bin/activate` |

같은 터미널에서 의존성을 설치하고 서버를 실행합니다.

```sh
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

터미널에 `Application startup complete`가 표시되면 [localhost:8000](http://localhost:8000)을 엽니다. 종료는 Ctrl+C입니다. 로그인과 접근 제어가 없는 개인 실습용 서비스이므로 로컬에서만 실행하세요.

첫 실행 시 프로젝트 루트에 `database.db`가 생기고 빈 `posts` 테이블이 만들어집니다. 위 소개 화면처럼 예시 6건을 넣으려면 서버 실행 전에 `python -m app.demo`를 실행하세요. 글이 하나라도 있으면 추가하지 않습니다.

다른 SQLite 파일을 쓰려면 서버 시작 전에 PowerShell에서 `$env:DEVLOG_DB = "practice.db"`, Bash에서 `export DEVLOG_DB=practice.db`를 실행합니다. 이 값은 파일 경로입니다. [database.py](app/database.py)가 작업 디렉터리를 기준으로 절대 경로를 구한 뒤 `sqlite:///`를 붙여 SQLAlchemy 연결 URL을 만듭니다.

## 실행 결과

2026년 12월 19일(KST) Windows에서 저장소를 새로 복제한 뒤 기본 설정으로 실행했습니다. 예시 데이터는 넣지 않았습니다.

### 홈 화면과 서버 재시작

Chrome에서 `http://localhost:8000/`에 접속하면 **오늘의 배움을 기록하세요.** 문구와 최근 기록이 표시됩니다. 글 한 건을 등록하고 서버를 재시작한 뒤 상세 화면과 홈에서 같은 제목을 확인했습니다.

![localhost:8000 주소창과 최근 기록 SQLite in FastAPI](docs/evidence/browser.png)

[Uvicorn 실행 로그](docs/evidence/server.txt)에서 첫 프로세스의 등록 요청과 두 번째 프로세스의 상세·홈 조회를 확인할 수 있습니다.

```text
INFO:     Started server process [24560]
INFO:     Application startup complete.
INFO:     127.0.0.1:7871 - "GET / HTTP/1.1" 200 OK
INFO:     127.0.0.1:7873 - "POST /posts HTTP/1.1" 303 See Other
INFO:     Started server process [24700]
INFO:     Application startup complete.
INFO:     127.0.0.1:7881 - "GET /posts/1 HTTP/1.1" 200 OK
INFO:     127.0.0.1:7909 - "GET / HTTP/1.1" 200 OK
```

### database.db 생성과 저장 확인

실행 전 PowerShell에서 `Test-Path database.db`의 결과는 `False`였습니다. 서버 시작 직후 프로젝트 루트에 8,192바이트의 `database.db`가 생성됐고 `SELECT count(*) FROM posts`의 결과는 0이었습니다. 등록 후 SQLite를 읽기 전용으로 열어 다음 결과를 확인했습니다.

```text
Get-Item database.db | Format-Table Name, Length
Name        Length
----        ------
database.db   8192

sqlite3 -readonly database.db ".tables"
posts

sqlite3 -readonly database.db "SELECT id,title,category FROM posts;"
1|SQLite in FastAPI|Database
```

<details>
<summary>실제 실행 명령과 출력을 이미지로 보기</summary>

아래 이미지는 서버 로그와 PowerShell, SQLite 출력을 읽기 쉽게 렌더링한 자료입니다.

![서버 시작과 요청 로그](docs/evidence/server.png)

![database.db 파일과 테이블 목록](docs/evidence/database.png)

![posts 스키마와 등록한 글](docs/evidence/query.png)

</details>

## 시스템 아키텍처

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/stack-dark.png">
  <img src="docs/diagrams/stack.png" width="100%" alt="브라우저에서 FastAPI 라우터와 PostService를 거쳐 SQLAlchemy 저장소가 SQLite에 접근하는 구조">
</picture>

[stack-diagram](https://github.com/caru-ini/stack-diagram)으로 제작했습니다. 로고 출처는 SVGL과 Devicon입니다.

| 계층 | 코드와 책임 |
| :--- | :--- |
| 요청과 응답 | [라우터](app/routers/posts.py)가 FastAPI `Form()`으로 입력값을 받아 서비스에 전달하고, 화면 또는 303 응답을 선택합니다. |
| 서비스 | [PostService](app/services/posts.py)가 필수값과 대상 글의 존재를 검사합니다. 조회 결과는 [PostView](app/schemas/post.py)로 변환합니다. |
| 저장소 | [PostRepository](app/repositories/posts.py)가 ORM 조회, 검색, 정렬, 저장, 삭제를 처리합니다. [get_db](app/database.py)를 `Depends`로 주입해 요청마다 세션을 열고 닫습니다. |
| 모델 | [Post](app/models/post.py) 한 개를 SQLite의 `posts` 테이블에 매핑합니다. 필드는 id, title, content, category, created_at, updated_at입니다. 시각은 한국 시간으로 기록합니다. |
| 화면 | [Jinja2 템플릿](app/templates)이 서버에서 HTML을 생성합니다. 작성과 수정은 같은 폼을 쓰며 사용자 입력은 자동 이스케이프합니다. |

### 계층을 분리하는 이유

등록과 수정 라우터가 각각 검증과 SQL을 처리하면 같은 규칙을 여러 곳에서 수정해야 합니다. 한쪽만 고치면 등록할 때 거부한 공백 제목을 수정할 때 허용하는 문제가 생길 수 있습니다.

| 변경 사례 | 계층을 분리하지 않은 경우 | 현재 구조에서 수정할 곳 |
|---|---|---|
| 공백 제목 거부 | 등록과 수정 경로의 검증을 각각 수정 | 공통 규칙은 `PostService.save()`에서 검사 |
| 검색 대상에 본문 추가 | 화면 처리 코드에서 쿼리를 찾아 수정 | `PostRepository.search()`에서 조회 조건 변경 |
| 없는 글 안내 변경 | 각 경로의 오류 응답을 확인 | [공통 예외 처리기](app/main.py)의 `missing()`에서 변경 |

`GET /posts/1` 요청은 라우터의 `detail()` → `PostService.detail()` → `PostRepository.get()` → SQLite 순으로 글을 찾습니다. 서비스는 조회한 모델을 `PostView`로 변환합니다. 글이 없으면 `MissingPost`를 발생시키고 공통 처리기가 [error.html](app/templates/error.html)을 HTTP 404로 반환합니다. 사용자는 ‘전체 기록으로 돌아가기’로 목록을 열 수 있습니다.

## HTTP 요청과 CRUD

| GET으로 읽는 화면 | POST로 변경하는 작업 | 성공 후 이동 |
|---|---|---|
| `/` · `/posts` | — | 최근 기록 · 검색 목록 |
| `/posts/new` | `/posts` | 새 글 상세 |
| `/posts/{id}/edit` | `/posts/{id}/edit` | 수정한 글 상세 |
| `/posts/{id}` | `/posts/{id}/delete` | 전체 기록 |

POST 응답으로 상세 HTML을 바로 보내면 새로고침 시 브라우저가 같은 폼을 다시 전송할 수 있습니다. 등록에 성공하면 서버가 `303 See Other`와 새 글 주소를 보냅니다. 브라우저는 GET으로 해당 주소를 읽습니다. 이때 새로고침하면 상세 조회만 반복됩니다. 이 흐름이 PRG(Post-Redirect-Get)입니다. 입력 오류는 422, 없는 글은 404, DB 오류는 503 안내 화면을 반환합니다.

## 데이터베이스와 ORM

[앱 시작 시](app/main.py) `Base.metadata.create_all(engine)`이 없는 테이블을 생성합니다. 요청마다 `Depends(get_db)`가 SQLAlchemy 세션을 열고 저장소에 전달합니다. 저장소가 쓰기를 커밋하고 요청 처리가 끝나면 `with Session(...)` 블록을 벗어나 세션이 닫힙니다.

```text
PostRepository → Session → SQLite의 posts 테이블
등록   Post() → add → commit           → INSERT
조회   get 또는 select                 → SELECT → Post → PostView
수정   조회한 Post의 속성 변경 → commit → UPDATE
삭제   조회한 Post → delete → commit   → DELETE
```

### 모델 연관관계 변경 예시

현재 모델은 `Post` 하나입니다. 댓글을 추가한다면 게시글 한 개에 댓글이 0개 이상 속하고 각 댓글은 게시글 하나를 참조합니다.

```mermaid
erDiagram
    POST ||--o{ COMMENT : has
    POST {
        int id PK
        string title
    }
    COMMENT {
        int id PK
        int post_id FK
        string content
    }
```

1. `Comment.post_id`에 외래키를 지정합니다. 양쪽 `relationship`의 `back_populates`는 상대 모델의 속성 이름을 가리킵니다.
2. 기존 DB를 백업하고 두 모델을 메타데이터에 등록합니다. Alembic 등으로 마이그레이션을 만들어 검토한 뒤 적용합니다. `create_all()`은 기존 테이블의 열이나 제약 조건을 변경하지 않습니다.
3. 저장소에 댓글 조회·저장을 추가하고 서비스에서 대상 글의 존재를 확인합니다. 아래 예시는 ORM으로 글을 삭제할 때 댓글도 삭제합니다. SQLite에서 외래키를 강제하려면 연결마다 `PRAGMA foreign_keys=ON`을 설정합니다.
4. 테스트 DB에서 기존 글 보존, 한 글에 댓글 두 개 등록, 없는 글에 등록 거부, 글 삭제 후 댓글 제거를 확인합니다.

```python
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Post(Base):
    __tablename__ = "posts"
    id: Mapped[int] = mapped_column(primary_key=True)
    # 기존 제목, 본문 등은 생략
    comments: Mapped[list["Comment"]] = relationship(
        back_populates="post", cascade="all, delete-orphan"
    )


class Comment(Base):
    __tablename__ = "comments"
    id: Mapped[int] = mapped_column(primary_key=True)
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id"))
    content: Mapped[str]
    post: Mapped[Post] = relationship(back_populates="comments")
```

## SSR에서 REST API로 전환한다면

현재는 서버가 Jinja2로 HTML을 만드는 서버 사이드 렌더링(SSR)을 사용합니다. 화면을 별도 프런트엔드로 옮기고 FastAPI가 JSON을 제공하도록 바꾸면 다음처럼 역할이 달라집니다.

| 작업 | 현재 SSR | REST API와 별도 프런트엔드 |
|---|---|---|
| 상세 조회 | `GET /posts/1` → `detail.html` | `GET /api/posts/1` → JSON을 받아 화면 구성 |
| 등록 | HTML 폼 → `Form()` → 303 | `POST /api/posts` → 201과 새 글 ID → 프런트에서 상세 화면으로 이동 |
| 수정·삭제 | 폼에서 편집·삭제 경로로 POST | 전체 교체는 PUT, 일부 변경은 PATCH, 삭제는 DELETE |
| 오류 | 서버가 오류 문구와 폼을 렌더링 | 프런트가 입력값을 유지하고 422 필드 오류나 404 안내를 표시 |

예를 들어 등록 라우터는 아래 Pydantic 모델로 JSON 요청을 받도록 바꿀 수 있습니다. 현재 서버의 `PostView`는 조회용 데이터 클래스입니다.

```python
from pydantic import BaseModel, Field


class PostCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)
    category: str
```

라우터는 요청 모델의 값을 기존 `PostService.save()`에 전달합니다. 공백 제거와 카테고리 검사는 서비스에서 계속 수행하고 저장소도 재사용합니다. HTML을 반환하던 예외 처리기는 API 요청에 JSON 오류를 보내야 합니다. 프런트엔드는 목록·폼·상세 템플릿을 대체하고 요청 중 표시, 저장 후 이동, 실패 시 재시도도 처리합니다.

## 검증

```sh
python -m unittest discover -v
python -c "import sqlite3; print(sqlite3.connect('file:database.db?mode=ro', uri=True).execute('SELECT id, title, category FROM posts ORDER BY id DESC LIMIT 5').fetchall())"
```

두 번째 명령은 기본 DB를 직접 조회합니다. [자동 테스트 26개](tests/test_http.py)는 별도 포트의 Uvicorn과 임시 SQLite 파일을 사용합니다. Windows에서 Python 3.10.9와 3.12.6으로 각각 통과했습니다.

- [x] 홈 링크, 작성·수정 폼, 상세 필드, 빈 목록 및 없는 글 안내
- [x] 등록·수정·삭제의 303 응답, 새로고침 후 중복 여부, 서버 재시작 후 저장값
- [x] 제목·본문 검색, 카테고리 조합, 페이지 이동과 정렬
- [x] 입력값 보존, HTML 이스케이프, DB 쓰기 실패 후 원본 보존
- [x] Chromium에서 모바일 작성, 수정, 삭제 취소와 확정 확인

## 트러블슈팅

**검색창에 %를 입력하면 모든 글이 나오는 문제**

SQL LIKE에서 `%`와 `_`는 패턴 문자입니다. 제목과 본문 검색에 `contains(..., autoescape=True)`를 적용해 입력한 문자 그대로 검색합니다.

**Windows에서 테스트 후 DB 파일이 잠기는 문제**

가상환경 실행기만 종료하면 실제 서버 프로세스가 파일을 계속 열어 둘 수 있었습니다. 테스트에서 서버를 별도 프로세스로 직접 실행하고 종료와 대기까지 마친 뒤 임시 폴더를 정리합니다.

**Python 3.10에서 패키지 설치 실패**

일부 최신 버전이 Python 3.11 이상을 요구했습니다. [직접 의존성 5개](requirements.txt)의 호환 범위를 지정하고 3.10 전용 가상환경에서 다시 설치해 검증했습니다.
