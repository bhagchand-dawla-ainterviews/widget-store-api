# Widget Store API

A tiny FastAPI service for managing widgets, backed by an in-memory store.
Used as a coding assessment — see [`PROBLEM.md`](./PROBLEM.md) for the task.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload     # docs at http://127.0.0.1:8000/docs
```

## Test

```bash
pytest
```

## Endpoints

| Method | Path             | Description                          |
|--------|------------------|--------------------------------------|
| GET    | `/widgets`       | List widgets (`?in_stock=true/false`) |
| GET    | `/widgets/{id}`  | Get one widget                       |
| POST   | `/widgets`       | Create a widget                      |
| PATCH  | `/widgets/{id}`  | Partial update *(to be implemented)* |

## Layout

```
app/
  db.py       # in-memory store + seed data
  models.py   # pydantic schemas
  main.py     # FastAPI app + routes
tests/
  test_widgets.py
```
