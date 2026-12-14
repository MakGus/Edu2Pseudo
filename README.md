# Edu2Pseudo

Учебный прототип LLM-ассистента для преобразования условий алгоритмических задач с естественного языка в псевдокод.

## Требования

- Python 3.10 или новее
- API-ключ Yandex Cloud AI Studio
- Folder ID каталога Yandex Cloud с доступом к Foundation Models

## Установка в Windows

Откройте PowerShell в папке проекта и выполните:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Если PowerShell запрещает активацию окружения, можно выполнить установку без активации:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Настройка

Откройте файл `.env` и замените значения:

```env
YANDEX_API_KEY=ваш_API_ключ
YANDEX_FOLDER_ID=ваш_FOLDER_ID
YANDEX_MODEL_URI=
```

Не добавляйте кавычки вокруг значений. Не публикуйте `.env` и не отправляйте его в чаты.

Если используете конкретную модель, укажите её URI в формате, который отображается в документации и консоли Yandex Cloud. При пустом `YANDEX_MODEL_URI` приложение использует `gpt://<FOLDER_ID>/yandexgpt-5.1`.

## Запуск

```powershell
streamlit run app.py
```

Приложение откроется в браузере по локальному адресу, который покажет Streamlit (обычно http://localhost:8501).

## Важное замечание

Это прототип для учебного исследования, а не формальный верификатор алгоритмов. Ответы LLM могут содержать ошибки. Каждый результат необходимо проверять по исходному условию и тестовым примерам.
