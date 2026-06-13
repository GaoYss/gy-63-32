from fastapi import HTTPException

from app.modules.members import repository as members_repo
from app.modules.levels.validators import ensure_level_exists


def ensure_member_exists(member_id: int) -> None:
    member = members_repo.get_member(member_id)
    if not member:
        raise HTTPException(status_code=404, detail="会员不存在")


def validate_level_id(level_id: int | None) -> None:
    if level_id is not None:
        ensure_level_exists(level_id)
