from datetime import datetime

from app.core.store import store


def get_member(member_id: int) -> dict | None:
    return store.members.get(member_id)


def update_member_points(member_id: int, points: int) -> dict:
    member = store.members[member_id]
    member["points"] = points
    return member


def list_rewards() -> list[dict]:
    return list(store.rewards.values())


def get_reward(reward_id: int) -> dict | None:
    return store.rewards.get(reward_id)


def update_reward(reward_id: int, updates: dict) -> dict:
    existing = store.rewards[reward_id]
    existing.update(updates)
    return existing


def list_point_records(member_id: int | None = None) -> list[dict]:
    records = store.point_records
    if member_id is not None:
        records = [record for record in records if record["member_id"] == member_id]
    return records


def create_point_record(
    member_id: int,
    change: int,
    record_type: str,
    note: str,
) -> dict:
    record = {
        "id": store.next_record_id(),
        "member_id": member_id,
        "change": change,
        "type": record_type,
        "note": note,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    store.point_records.append(record)
    return record
