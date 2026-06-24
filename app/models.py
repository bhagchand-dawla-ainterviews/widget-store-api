"""Pydantic schemas for the widget store."""

from pydantic import BaseModel, Field


class WidgetIn(BaseModel):
    """Payload for creating a widget."""

    name: str
    price: float = Field(ge=0)
    in_stock: bool = True


class Widget(WidgetIn):
    """A stored widget (adds the server-assigned id)."""

    id: int
