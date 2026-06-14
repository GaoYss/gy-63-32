from app.modules.points import repository as points_repo
from app.modules.points.models import PointAdjustRequest, PointRecord, RedeemRequest, RedeemResult, Reward
from app.modules.points.validators import validate_point_adjust, validate_redeem
from app.modules.members import service as members_service


def list_rewards() -> list[Reward]:
    return [Reward(**reward) for reward in points_repo.list_rewards()]


def list_point_records(member_id: int | None = None) -> list[PointRecord]:
    return [PointRecord(**record) for record in points_repo.list_point_records(member_id)]


def redeem_reward(payload: RedeemRequest) -> RedeemResult:
    member, reward = validate_redeem(payload.member_id, payload.reward_id)

    points_cost = reward["points_cost"]
    new_stock = reward["stock"] - 1

    updated_member = members_service.adjust_member_points(member["id"], -points_cost)
    points_repo.update_reward(reward["id"], {"stock": new_stock})

    record = points_repo.create_point_record(
        member_id=member["id"],
        change=-points_cost,
        record_type="redeem",
        note=f"兑换{reward['title']}",
    )

    updated_reward = points_repo.get_reward(reward["id"])

    return RedeemResult(
        member_id=member["id"],
        reward=Reward(**updated_reward),
        remaining_points=updated_member["points"],
        record=PointRecord(**record),
    )


def adjust_points(payload: PointAdjustRequest) -> PointRecord:
    validate_point_adjust(payload.member_id, payload.change)

    members_service.adjust_member_points(payload.member_id, payload.change)

    record_type = "earn" if payload.change > 0 else "adjust"
    record = points_repo.create_point_record(
        member_id=payload.member_id,
        change=payload.change,
        record_type=record_type,
        note=payload.note,
    )
    return PointRecord(**record)
