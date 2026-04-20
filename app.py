import os

import requests
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request


load_dotenv(override=True)

app = Flask(__name__)


def require_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def env_or_default(name: str, default: str) -> str:
    return os.getenv(name, default).strip()


def notion_headers() -> dict:
    return {
        "Authorization": f"Bearer {require_env('NOTION_TOKEN')}",
        "Content-Type": "application/json",
        "Notion-Version": env_or_default("NOTION_API_VERSION", "2025-09-03"),
    }


def build_notion_properties(content: str, due_date: str | None) -> dict:
    title_property = require_env("NOTION_TITLE_PROPERTY")
    date_property = env_or_default("NOTION_DATE_PROPERTY", "날짜")
    done_property = env_or_default("NOTION_DONE_PROPERTY", "완료")

    properties = {
        title_property: {
            "title": [
                {
                    "text": {
                        "content": content,
                    }
                }
            ]
        },
        done_property: {"checkbox": False},
    }

    if due_date:
        properties[date_property] = {"date": {"start": due_date}}

    return properties


def create_notion_page(content: str, due_date: str | None) -> None:
    data_source_id = os.getenv("NOTION_DATA_SOURCE_ID", "").strip()
    database_id = os.getenv("NOTION_DATABASE_ID", "").strip()

    if data_source_id:
        parent = {"type": "data_source_id", "data_source_id": data_source_id}
    elif database_id:
        parent = {"database_id": database_id}
    else:
        raise RuntimeError("Missing required environment variable: NOTION_DATA_SOURCE_ID or NOTION_DATABASE_ID")

    payload = {
        "parent": parent,
        "properties": build_notion_properties(content, due_date),
    }

    response = requests.post(
        "https://api.notion.com/v1/pages",
        headers=notion_headers(),
        json=payload,
        timeout=15,
    )

    if not response.ok:
        raise RuntimeError(response.text)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"ok": True})


@app.post("/capture")
def capture():
    data = request.get_json(silent=True) or {}
    content = (data.get("content") or "").strip()
    due_date = (data.get("date") or "").strip() or None

    if not content:
        return jsonify({"ok": False, "message": "내용을 입력해 주세요."}), 400

    try:
        create_notion_page(content, due_date)
    except Exception as exc:  # pragma: no cover - simple MVP error surface
        return (
            jsonify(
                {
                    "ok": False,
                    "message": "노션 저장에 실패했어요. 환경변수와 DB 속성을 확인해 주세요.",
                    "detail": str(exc),
                }
            ),
            500,
        )

    return jsonify({"ok": True, "message": "노션 할일 DB에 저장했어요."})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
