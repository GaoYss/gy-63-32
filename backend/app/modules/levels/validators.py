from fastapi import HTTPException

from app.modules.levels import repository as levels_repo


def ensure_level_exists(level_id: int) -> None:
    level = levels_repo.get_level(level_id)
    if not level:
        raise HTTPException(status_code=404, detail="会员等级不存在")
