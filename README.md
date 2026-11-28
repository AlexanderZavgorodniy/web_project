# Simple FastAPI Project

Простое API на FastAPI с тестами pytest и Jenkins pipeline.

## Запуск

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API: http://127.0.0.1:8000  
Документация: http://127.0.0.1:8000/docs

## Тесты

```powershell
.\venv\Scripts\Activate.ps1
pytest -v
```

## Эндпоинты

| Метод | Путь | Описание |
|-------|------|----------|
| GET | `/` | Приветствие |
| GET | `/health` | Health check |
| GET | `/items` | Список товаров |
| GET | `/items/{id}` | Получить товар |
| POST | `/items` | Создать товар |

## Jenkins

`Jenkinsfile` рассчитан на Linux-агент: создаёт venv, ставит зависимости и запускает `pytest`.
