from app.modules.levels import repository as levels_repo
from app.modules.levels.models import Level, LevelCreate
from app.modules.levels.validators import ensure_level_exists


def list_levels() -> list[Level]:
    return [Level(**level) for level in levels_repo.list_levels()]


def create_level(payload: LevelCreate) -> Level:
    level = levels_repo.create_level(payload)
    return Level(**level)


def get_level(level_id: int) -> Level:
    ensure_level_exists(level_id)
    return Level(**levels_repo.get_level(level_id))
