"""In-memory widget store with seed data.

Deliberately tiny — no real database — so the assessment is self-contained.
`reset()` rebuilds the seed; tests call it before each case.
"""

_widgets = []
_next_id = 1

SEED = [
    {"name": "Gizmo", "price": 9.99, "in_stock": True},
    {"name": "Sprocket", "price": 4.50, "in_stock": False},
    {"name": "Cog", "price": 12.00, "in_stock": True},
]


def reset():
    """Clear the store and re-insert the seed widgets."""
    global _widgets, _next_id
    _widgets = []
    _next_id = 1
    for item in SEED:
        create_widget(dict(item))


def all_widgets():
    return list(_widgets)


def get_widget(widget_id):
    return next((w for w in _widgets if w["id"] == widget_id), None)


def create_widget(data):
    global _next_id
    widget = {"id": _next_id, **data}
    _widgets.append(widget)
    _next_id += 1
    return widget


def update_widget(widget_id, changes):
    """Apply `changes` to a widget in place; return it, or None if not found."""
    widget = get_widget(widget_id)
    if widget is None:
        return None
    widget.update(changes)
    return widget
