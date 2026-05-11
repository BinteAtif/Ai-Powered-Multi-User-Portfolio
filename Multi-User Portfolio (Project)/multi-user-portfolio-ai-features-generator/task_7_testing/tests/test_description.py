import pytest
from task_2_schemas.schemas.ai import ProjectDescGenerateRequest

async def test_project_description(client):
    request = ProjectDescGenerateRequest(
        title="AI-Powered Car Rental Recommendation System",
        category="AI/ML",
        tech_stack=["Python", "FastAPI", "MongoDB", "Grok AI"],
        key_features=["Real-time recommendations", "Content-based filtering"],
        achievements=["Increased booking rate by 35%"],
        challenge="Cold start problem for new users"
    )

    response = await client.post("/api/ai/generate-description", json=request.dict())
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["description"]) > 80