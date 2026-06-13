from app.core.store import store
from app.modules.presales.models import PresaleCreate, PresaleOrderCreate


def get_member(member_id: int) -> dict | None:
    return store.members.get(member_id)


def list_presales() -> list[dict]:
    return list(store.presales.values())


def get_presale(presale_id: int) -> dict | None:
    return store.presales.get(presale_id)


def create_presale(payload: PresaleCreate) -> dict:
    presale_id = store.next_id(store.presales)
    presale = {"id": presale_id, **payload.model_dump()}
    store.presales[presale_id] = presale
    return presale


def update_presale(presale_id: int, updates: dict) -> dict:
    existing = store.presales[presale_id]
    existing.update(updates)
    return existing


def list_presale_orders() -> list[dict]:
    return list(store.presale_orders)


def create_presale_order(payload: PresaleOrderCreate, presale: dict) -> dict:
    order = {
        "id": store.next_order_id(),
        "member_id": payload.member_id,
        "presale_id": payload.presale_id,
        "quantity": payload.quantity,
        "amount": round(presale["price"] * payload.quantity, 2),
        "status": "reserved",
    }
    store.presale_orders.append(order)
    return order
