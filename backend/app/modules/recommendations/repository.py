from app.core.store import store


def list_fruits() -> list[dict]:
    return list(store.fruits.values())


def get_member_favorites(member_id: int) -> set[str]:
    member = store.members.get(member_id)
    if member:
        return set(member["favorite_categories"])
    return set()
