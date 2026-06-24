# Task: Fix the Widget Store API

This service has a **failing test suite**. Your job is to make it green by fixing
one bug and implementing one missing endpoint.

## 1. Fix the stock filter
`GET /widgets?in_stock=true` should return **only** widgets that are in stock.
Right now the `in_stock` query param is accepted but ignored — it returns
everything. Make the filter actually work (and `in_stock=false` should return
only out-of-stock widgets).

## 2. Implement `PATCH /widgets/{id}`
A partial update of a single widget:
- Only the fields sent in the body change; everything else stays as-is.
- `price` must be `>= 0` — a negative price is rejected with **422**.
- Unknown fields (e.g. `color`) are rejected with **422**.
- Updating a widget that doesn't exist returns **404**.

## Done when
```bash
pytest
```
is fully green. Work with the AI agent to get there. Keep your changes minimal
and consistent with the patterns already in the codebase — no unrelated rewrites.

## Run it locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload      # http://127.0.0.1:8000/docs
pytest                              # run the tests
```
