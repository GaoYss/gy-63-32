from app.core.store import store


def list_fruits() -> list[dict]:
    return list(store.fruits.values())
