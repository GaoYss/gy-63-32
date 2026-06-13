from app.modules.recommendations import repository as recommendations_repo
from app.modules.recommendations.models import FruitRecommendation


def list_recommendations(member_id: int | None = None) -> list[FruitRecommendation]:
    favorites = recommendations_repo.get_member_favorites(member_id) if member_id else set()

    recommendations = []
    for fruit in recommendations_repo.list_fruits():
        reason = "新鲜度高，适合作为今日主推"
        if fruit["category"] in favorites:
            reason = "匹配会员偏好，建议优先推荐"
        elif fruit["freshness_score"] >= 96:
            reason = "到店批次新鲜度高，可提升复购"
        recommendations.append(FruitRecommendation(**fruit, reason=reason))

    return sorted(
        recommendations,
        key=lambda item: (item.category not in favorites, -item.freshness_score),
    )
