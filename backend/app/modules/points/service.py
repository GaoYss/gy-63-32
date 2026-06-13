from app.modules.points import repository as points_repo
from app.modules.points.models import PointAdjustRequest, PointRecord, RedeemRequest, RedeemResult, Reward
from app.modules.points.validators import validate_point_adjust, validate_redeem


def list_rewards() -> list[Reward]:
    return [Reward(**reward) for reward in points_repo.list_rewards()]


def list_point_records(member_id: int | None = None) -> list[PointRecord]:
    return [PointRecord(**record) for record in points_repo.list_point_records(member_id)]


def redeem_reward(payload: RedeemRequest) -> RedeemResult:
    member, reward = validate_redeem(payload.member_id, payload.reward_id)

    new_points = member["points"] - reward["points_cost"]
    new_stock = reward["stock"] - 1

    points_repo.update_member_points(member["id"], new_points)
    points_repo.update_reward(reward["id"], {"stock": new_stock})

    record = points_repo.create_point_record(
        member_id=member["id"],
        change=-reward["points_cost"],
        record_type="redeem",
        note=f"兑换{reward['title']}",
    )

    updated_reward = points_repo.get_reward(reward["id"])

    return RedeemResult(
        member_id=member["id"],
        reward=Reward(**updated_reward),
        remaining_points=new_points,
        record=PointRecord(**record),
    )


def adjust_points(payload: PointAdjustRequest) -> PointRecord:
    member = validate_point_adjust(payload.member_id, payload.change)

    new_points = member["points"] + payload.change
    points_repo.update_member_points(member["id"], new_points)

    record_type = "earn" if payload.change > 0 else "adjust"
    record = points_repo.create_point_record(
        member_id=member["id"],
        change=payload.change,
        record_type=record_type,
        note=payload.note,
    )
    return PointRecord(**record)
