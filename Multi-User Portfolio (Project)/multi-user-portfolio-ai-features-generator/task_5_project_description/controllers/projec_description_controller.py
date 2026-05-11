from fastapi import APIRouter, HTTPException
from loguru import logger
from task_2_schemas.schemas.ai import ProjectDescGenerateRequest, ProjectDescResponse
from task_3_prompts_service.services.ai_service import generate_content
from task_3_prompts_service.services.prompts import PROJECT_SYSTEM_PROMPT
from task_3_prompts_service.services.quality_check import advanced_quality_check
from datetime import datetime

router = APIRouter(prefix="/api/ai", tags=["AI Generation"])


@router.post("/generate-description", response_model=ProjectDescResponse)
async def generate_project_description(request: ProjectDescGenerateRequest):
    """
    Project Description Generator with Advanced Quality Check
    As per Project Document
    """
    try:
        logger.info(f"Generating description for project: {request.title}")

        user_prompt = f"""
        Write a compelling and professional project description for a developer portfolio.

        Project Title: {request.title}
        Category: {request.category}
        Tech Stack: {', '.join(request.tech_stack)}

        Key Features: {', '.join(request.key_features) if request.key_features else 'None specified'}
        Achievements / Impact: {', '.join(request.achievements) if request.achievements else 'None specified'}
        Technical Challenge: {request.challenge or 'None specified'}

        Requirements:
        - Length: 120 to 180 words
        - Start with a strong engaging hook
        - Explain technical solution clearly
        - Highlight impact and results
        - Sound professional and impressive
        - Return ONLY the description text, no extra explanations.
        """

        # Generate using Grok
        generated_description = await generate_content(
            system_prompt=PROJECT_SYSTEM_PROMPT,
            user_prompt=user_prompt.strip(),
            max_tokens=450,
            temperature=0.72
        )

        # Advanced Quality Check
        quality = await advanced_quality_check(generated_description, content_type="project")

        if not quality["passed"]:
            logger.warning(f"Project description quality low | Score: {quality['quality_score']}")

        logger.info(f"Project description generated successfully | Quality: {quality['quality_score']}/100")

        return ProjectDescResponse(
            success=True,
            description=generated_description,
            word_count=quality["word_count"],
            quality_score=quality["quality_score"],
            issues=quality["issues"],
            generated_at=datetime.utcnow()
        )

    except Exception as e:
        logger.error(f"Project description generation failed: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to generate project description."
        )