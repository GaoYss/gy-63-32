from app.modules.presales import repository as presales_repo
from app.modules.presales.models import Presale, PresaleCreate, PresaleOrder, PresaleOrderCreate
from app.modules.presales.validators import validate_presale_dates, validate_reserve


def _presale(data: dict) -> Presale:
    return Presale(**data, remaining=data["quota"] - data["reserved"])


def list_presales() -> list[Presale]:
    return [_presale(presale) for presale in presales_repo.list_presales()]


def list_presale_orders() -> list[PresaleOrder]:
    return [PresaleOrder(**order) for order in presales_repo.list_presale_orders()]


def create_presale(payload: PresaleCreate) -> Presale:
    validate_presale_dates(payload.start_date, payload.end_date)
    presale = presales_repo.create_presale(payload)
    return _presale(presale)


def reserve_presale(payload: PresaleOrderCreate) -> PresaleOrder:
    _, presale = validate_reserve(payload.member_id, payload.presale_id, payload.quantity)

    presales_repo.update_presale(
        payload.presale_id,
        {"reserved": presale["reserved"] + payload.quantity},
    )

    updated_presale = presales_repo.get_presale(payload.presale_id)
    order = presales_repo.create_presale_order(payload, updated_presale)
    return PresaleOrder(**order)
