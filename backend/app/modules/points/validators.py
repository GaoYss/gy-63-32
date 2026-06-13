from fastapi import HTTPException

from app.modules.points import repository as points_repo
from app.modules.members.validators import ensure_member_exists


def ensure_reward_exists(reward_id: int) -> None:
    reward = points_repo.get_reward(reward_id)
    if not reward:
        raise HTTPException(status_code=404, detail="兑换商品不存在")


def validate_redeem(member_id: int, reward_id: int) -> tuple[dict, dict]:
    ensure_member_exists(member_id)
    ensure_reward_exists(reward_id)

    member = points_repo.get_member(member_id)
    reward = points_repo.get_reward(reward_id)

    if reward["stock"] <= 0:
        raise HTTPException(status_code=400, detail="库存不足")
    if member["points"] < reward["points_cost"]:
        raise HTTPException(status_code=400, detail="会员积分不足")

    return member, reward


def validate_point_adjust(member_id: int, change: int) -> dict:
    ensure_member_exists(member_id)

    member = points_repo.get_member(member_id)
    if change == 0:
        raise HTTPException(status_code=400, detail="积分变动不能为0")
    if member["points"] + change < 0:
        raise HTTPException(status_code=400, detail="调整后积分不能小于0")

    return member
