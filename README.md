# Job Board API

REST API для сайта вакансий на FastAPI и SQLite. Проект в разработке.

## Запуск

1. `pip install -r requirements.txt`
2. `python create_table.py` (создаёт базу `jobs.db`, запускать один раз)
3. `uvicorn main:app --reload`
4. Документация: http://127.0.0.1:8000/docs

## Что уже работает

CRUD для вакансий: создание, чтение списка и одной вакансии, изменение, удаление.