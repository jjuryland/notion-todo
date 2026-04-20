# Notion Capture

노션 할일 DB에 빠르게 메모를 넣는 초간단 웹 캡처 도구입니다.

## 기능

- 내용 1줄만 넣어도 저장 가능
- 날짜는 선택 입력
- 기존 노션 할일 데이터베이스에 새 페이지 생성

## 필요한 환경변수

- `NOTION_TOKEN`
- `NOTION_DATABASE_ID`
- `NOTION_DATA_SOURCE_ID`
- `NOTION_TITLE_PROPERTY`
- `NOTION_DATE_PROPERTY`
- `NOTION_DONE_PROPERTY`
- `NOTION_API_VERSION`

현재 프로젝트에서 사용하는 값 예시는 아래와 같습니다.

```env
NOTION_TITLE_PROPERTY=할일
NOTION_DATE_PROPERTY=날짜
NOTION_DONE_PROPERTY=완료
NOTION_API_VERSION=2025-09-03
```

## 로컬 실행

```powershell
cd "C:\Users\kimju\OneDrive\문서\노션 캡처"
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

브라우저에서 `http://127.0.0.1:5000` 을 열면 됩니다.

## Render 배포

1. 이 폴더를 GitHub 저장소로 올립니다.
2. Render에서 `New +` → `Blueprint` 또는 `Web Service` 를 선택합니다.
3. 저장소를 연결합니다.
4. 환경변수에 아래 값을 넣습니다.

- `NOTION_TOKEN`
- `NOTION_DATABASE_ID`
- `NOTION_DATA_SOURCE_ID`
- `NOTION_TITLE_PROPERTY`
- `NOTION_DATE_PROPERTY`
- `NOTION_DONE_PROPERTY`
- `NOTION_API_VERSION`

5. 배포가 끝나면 발급된 URL을 휴대폰에서 열고 홈 화면에 추가해서 사용합니다.

## 메모

최근 노션 API는 데이터베이스 아래의 `data source` 를 부모로 써야 하는 경우가 있습니다.

- `NOTION_DATA_SOURCE_ID` 가 있으면 그 값을 우선 사용합니다.
- 없으면 `NOTION_DATABASE_ID` 로 시도합니다.

`does not contain any data sources accessible by this API bot` 오류가 나오면
원본 데이터 소스 ID를 넣어야 합니다.
