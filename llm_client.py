import os
from openai import OpenAI
from prompt import build_messages


def _required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value or value.startswith("ВСТАВЬ_"):
        raise RuntimeError(
            f"Не заполнена переменная {name} в файле .env. "
            "Откройте .env и вставьте соответствующее значение."
        )
    return value


def generate_pseudocode(task: str, task_type: str, detail_level: str) -> str:
    api_key = _required_env("YANDEX_API_KEY")
    folder_id = _required_env("YANDEX_FOLDER_ID")
    model_uri = os.getenv("YANDEX_MODEL_URI", "").strip()

    if not model_uri or "ВСТАВЬ_FOLDER_ID" in model_uri:
        model_uri = f"gpt://{folder_id}/yandexgpt-5.1"

    client = OpenAI(
        api_key=api_key,
        base_url="https://ai.api.cloud.yandex.net/v1",
        project=folder_id,
    )

    messages = build_messages(task, task_type, detail_level)

    response = client.chat.completions.create(
        model=model_uri,
        messages=messages,
        temperature=0.2,
        max_tokens=2500,
    )
    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("Модель вернула пустой ответ.")
    return content
