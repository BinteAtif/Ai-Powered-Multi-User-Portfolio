import pytest
from task_2_schemas.schemas.ai import OptimizationTipsRequest

async def test_portfolio_optimization(client):
    request = OptimizationTipsRequest(
        name="Rehman Ahmad",
        role="AI Developer",
        skills=["Python", "FastAPI", "Machine Learning"],
        projects_count=4,
        experience_count=2,
        bio="Experienced AI developer..."
    )

    response = await client.post("/api/ai/portfolio-tips", json=request.dict())
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["tips"]) >= 5
    assert 0 <= data["overall_score"] <= 100