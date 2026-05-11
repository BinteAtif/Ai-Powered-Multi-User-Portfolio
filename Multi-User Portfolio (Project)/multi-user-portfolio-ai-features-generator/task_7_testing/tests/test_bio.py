import pytest
from task_2_schemas.schemas.ai import BioGenerateRequest

async def test_bio_generator(client):
    request = BioGenerateRequest(
        name="Rehman Ahmad",
        role="AI Developer",
        tagline="Building Intelligent Systems",
        skills=["Python", "FastAPI", "Machine Learning", "LangChain"],
        experience=["AI Intern at TechNexus"],
        education="BS Computer Science - UVAS Lahore"
    )

    response = await client.post("/api/ai/generate-bio", json=request.dict())
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["bio"]) > 100
    assert data["quality_score"] >= 60