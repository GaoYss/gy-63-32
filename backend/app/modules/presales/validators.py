from fastapi import HTTPException

from app.modules.presales import repository as presales_repo
from app.modules.members.validators import ensure_member_exists
from app.modules.members import service as members_service


def ensure_presale_exists(presale_id: int) -> None:
    presale = presales_repo.get_presale(presale_id)
    if not presale:
        raise HTTPException(status_code=404, detail="预售活动不存在")


def validate_presale_dates(start_date, end_date, pickup_date=None) -> None:
    if end_date < start_date:
        raise HTTPException(status_code=400, detail="结束日期不能早于开始日期")
    if pickup_date is not None and pickup_date <= end_date:
        raise HTTPException(status_code=400, detail="提货日期必须晚于结束日期")


def validate_presale_prices(price: float, original_price: float) -> None:
    if original_price <= price:
        raise HTTPException(status_code=400, detail="原价必须大于预售价")


def validate_presale_create(payload) -> None:
    validate_presale_prices(payload.price, payload.original_price)
    validate_presale_dates(payload.start_date, payload.end_date, payload.pickup_date)


def validate_reserve(member_id: int, presale_id: int, quantity: int) -> tuple[dict, dict]:
    ensure_member_exists(member_id)
    ensure_presale_exists(presale_id)

    member = members_service.get_member_dict(member_id)
    presale = presales_repo.get_presale(presale_id)
    remaining = presale["quota"] - presale["reserved"]
    if quantity > remaining:
        raise HTTPException(status_code=400, detail="预售名额不足")

    return member, presale
