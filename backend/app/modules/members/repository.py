from app.core.store import store
from app.modules.members.models import MemberCreate, MemberUpdate


def list_members() -> list[dict]:
    return list(store.members.values())


def get_member(member_id: int) -> dict | None:
    return store.members.get(member_id)


def create_member(payload: MemberCreate) -> dict:
    member_id = store.next_id(store.members)
    member = {"id": member_id, **payload.model_dump()}
    store.members[member_id] = member
    return member


def update_member(member_id: int, updates: dict) -> dict:
    existing = store.members[member_id]
    existing.update(updates)
    return existing


def adjust_member_points(member_id: int, change: int) -> dict:
    member = store.members[member_id]
    member["points"] = member["points"] + change
    return member
