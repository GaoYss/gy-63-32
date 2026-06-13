from app.core.store import store
from app.modules.levels.models import LevelCreate


def list_levels() -> list[dict]:
    return sorted(store.levels.values(), key=lambda x: x["min_points"])


def get_level(level_id: int) -> dict | None:
    return store.levels.get(level_id)


def create_level(payload: LevelCreate) -> dict:
    level_id = store.next_id(store.levels)
    level = {"id": level_id, **payload.model_dump()}
    store.levels[level_id] = level
    return level
