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
<a href="#서비스-소개">서비스 소개</a> · <a href="#화면">화면</a> · <a href="#실행-방법">실행 방법</a> · <a href="#시스템-아키텍처">시스템 아키텍처</a> · <a href="#검증">검증</a> · <a href="#트러블슈팅">트러블슈팅</a>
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

Python 3.10 이상과 Git이 필요합니다. 비공개 저장소에 접근할 수 있는 계정으로 복제하세요.

```sh
git clone https://github.com/wp230/fastapi-board.git
cd fastapi-board
python -m venv .venv
```

PowerShell에서는 `.\.venv\Scripts\Activate.ps1`, Bash에서는 `source .venv/bin/activate`로 가상환경을 활성화합니다.

```sh
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

터미널에 `Application startup complete`가 표시되면 [localhost:8000](http://localhost:8000)을 엽니다. 종료는 Ctrl+C입니다. 로그인과 접근 제어가 없는 개인 실습용 서비스이므로 로컬에서만 실행하세요.

처음 실행하면 프로젝트 루트에 빈 `database.db`가 생깁니다. 스크린샷처럼 예시 6건을 넣으려면 서버 실행 전에 `python -m app.demo`를 실행하세요. 글이 하나라도 있으면 추가하지 않습니다. 다른 파일을 쓰려면 실행 전에 환경변수 `DEVLOG_DB`에 DB 경로를 지정합니다.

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

### 요청 흐름

| GET으로 읽는 화면 | POST로 변경하는 작업 | 성공 후 이동 |
|---|---|---|
| `/` · `/posts` | — | 최근 기록 · 검색 목록 |
| `/posts/new` | `/posts` | 새 글 상세 |
| `/posts/{id}/edit` | `/posts/{id}/edit` | 수정한 글 상세 |
| `/posts/{id}` | `/posts/{id}/delete` | 전체 기록 |

예를 들어 등록 요청에 성공하면 서버가 `303 See Other`와 새 글 주소를 보냅니다. 브라우저는 GET으로 해당 주소를 읽습니다. 이때 새로고침하면 상세 조회만 반복됩니다. 이 흐름이 PRG(Post-Redirect-Get)입니다. 입력 오류는 422, 없는 글은 404, DB 오류는 503 안내 화면을 반환합니다.

## 검증

```sh
python -m unittest discover -v
python -c "import sqlite3; print(sqlite3.connect('database.db').execute('SELECT id, title, category FROM posts ORDER BY id DESC LIMIT 5').fetchall())"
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
