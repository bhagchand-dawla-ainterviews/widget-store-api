"""Widget Store API.

See PROBLEM.md for the assessment task:
  1. The `in_stock` filter on GET /widgets is currently ignored — fix it.
  2. PATCH /widgets/{id} is not implemented yet — add it.
"""

from fastapi import FastAPI, HTTPException

from app import db
from app.models import WidgetIn

app = FastAPI(title="Widget Store API")

# Seed the in-memory store on import.
db.reset()


@app.get("/widgets")
def list_widgets(in_stock: bool | None = None):
    items = db.all_widgets()
    # BUG: the `in_stock` query param is accepted but never applied here,
    # so this always returns every widget regardless of the filter.
    return items


@app.get("/widgets/{widget_id}")
def get_widget(widget_id: int):
    widget = db.get_widget(widget_id)
    if widget is None:
        raise HTTPException(status_code=404, detail="Widget not found")
    return widget


@app.post("/widgets", status_code=201)
def create_widget(payload: WidgetIn):
    return db.create_widget(payload.model_dump())


# TODO: implement PATCH /widgets/{widget_id}
#   - partial update: only the fields sent in the body change
#   - price must be >= 0  -> 422 otherwise
#   - unknown fields are rejected -> 422
#   - unknown widget id -> 404
