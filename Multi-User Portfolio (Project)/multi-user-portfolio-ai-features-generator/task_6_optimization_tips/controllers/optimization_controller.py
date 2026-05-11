from fastapi import APIRouter, HTTPException
from loguru import logger
from task_2_schemas.schemas.ai import OptimizationTipsRequest, OptimizationTipsResponse
from task_3_prompts_service.services.ai_service import generate_content
from datetime import datetime

router = APIRouter(prefix="/api/ai", tags=["AI Generation"])


OPTIMIZATION_SYSTEM_PROMPT = """
You are an expert portfolio reviewer and senior career coach for AI/ML and Software Engineers.
Give honest, specific, and actionable advice to significantly improve a developer's portfolio.
"""


@router.post("/portfolio-tips", response_model=OptimizationTipsResponse)
async def generate_portfolio_tips(request: OptimizationTipsRequest):
    """
    Portfolio Optimization Tips Generator
    """
    try:
        logger.info(f"Generating optimization tips for {request.name}")

        user_prompt = f"""
        Review this portfolio and provide optimization tips:

        Name: {request.name}
        Role: {request.role}
        Total Projects: {request.projects_count}
        Experience Entries: {request.experience_count or 0}
        Skills Listed: {len(request.skills)}
        Bio Provided: {'Yes' if request.bio and len(request.bio) > 50 else 'No'}

        Give 6 to 8 specific, actionable tips to make this portfolio stand out.
        Focus on:
        - Content quality & storytelling
        - Technical depth
        - Achievements with metrics
        - Missing sections or improvements
        - Overall impact and professionalism

        Return as a clear numbered list.
        """

        tips_text = await generate_content(
            system_prompt=OPTIMIZATION_SYSTEM_PROMPT,
            user_prompt=user_prompt.strip(),
            max_tokens=700,
            temperature=0.65
        )

        # Split into list
        tips_list = [line.strip() for line in tips_text.split('\n') if line.strip() and len(line.strip()) > 10]

        overall_score = min(98, 35 + (request.projects_count * 10) + (len(request.skills) * 4))

        return OptimizationTipsResponse(
            success=True,
            tips=tips_list[:8],
            overall_score=overall_score,
            generated_at=datetime.utcnow()
        )

    except Exception as e:
        logger.error(f"Portfolio tips generation failed: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate optimization tips.")