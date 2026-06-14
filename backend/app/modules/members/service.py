from app.modules.levels.service import get_level
from app.modules.members import repository as members_repo
from app.modules.members.models import Member, MemberCreate, MemberUpdate
from app.modules.members.validators import ensure_member_exists, validate_level_id


def _with_level(member: dict) -> Member:
    level = get_level(member["level_id"])
    return Member(**member, level=level)


def list_members() -> list[Member]:
    return [_with_level(member) for member in members_repo.list_members()]


def get_member(member_id: int) -> Member:
    ensure_member_exists(member_id)
    return _with_level(members_repo.get_member(member_id))


def get_member_dict(member_id: int) -> dict | None:
    return members_repo.get_member(member_id)


def create_member(payload: MemberCreate) -> Member:
    validate_level_id(payload.level_id)
    member = members_repo.create_member(payload)
    return _with_level(member)


def update_member(member_id: int, payload: MemberUpdate) -> Member:
    ensure_member_exists(member_id)

    updates = payload.model_dump(exclude_unset=True)
    if "level_id" in updates:
        validate_level_id(updates["level_id"])
    member = members_repo.update_member(member_id, updates)
    return _with_level(member)


def adjust_member_points(member_id: int, change: int) -> dict:
    return members_repo.adjust_member_points(member_id, change)
