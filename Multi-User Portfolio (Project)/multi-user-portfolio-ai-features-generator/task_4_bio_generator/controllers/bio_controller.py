from fastapi import APIRouter, HTTPException
from loguru import logger
from task_2_schemas.schemas.ai import BioGenerateRequest, BioResponse
from task_3_prompts_service.services.ai_service import generate_content
from task_3_prompts_service.services.prompts import BIO_SYSTEM_PROMPT
from task_3_prompts_service.services.quality_check import advanced_quality_check
from datetime import datetime

router = APIRouter(prefix="/api/ai", tags=["AI Generation"])


@router.post("/generate-bio", response_model=BioResponse)
async def generate_bio(request: BioGenerateRequest):
    """
    Generate Professional Bio with Advanced Quality Check
    As per Project Document - Ayesha's Work
    """
    try:
        logger.info(f"Bio Generation Started for: {request.name} ({request.role})")

        # Build detailed prompt
        user_prompt = f"""
        Write a professional, engaging, and natural bio for a portfolio website.

        Full Name: {request.name}
        Current Role: {request.role}
        Tagline: {request.tagline or "Not provided"}
        Key Skills: {', '.join(request.skills) if request.skills else "Not provided"}
        Experience Highlights: {', '.join(request.experience) if request.experience else "Not provided"}
        Education: {request.education or "Not provided"}

        Important Instructions:
        - Write between 180 to 250 words
        - Use confident, modern, and natural tone
        - Highlight technical expertise and achievements
        - Avoid generic buzzwords completely
        - End with a forward-looking professional statement
        - Return ONLY the bio text. No explanations, no markdown.
        """

        # Generate bio using Grok
        generated_bio = await generate_content(
            system_prompt=BIO_SYSTEM_PROMPT,
            user_prompt=user_prompt.strip(),
            max_tokens=500,
            temperature=0.68
        )

        # ====================== ADVANCED QUALITY CHECK ======================
        quality = await advanced_quality_check(generated_bio, content_type="bio")

        if not quality["passed"]:
            logger.warning(f"Low quality bio detected | Score: {quality['quality_score']}/100 | Issues: {len(quality['issues'])}")

        logger.info(f"Bio generated successfully for {request.name} | Quality Score: {quality['quality_score']}")

        return BioResponse(
            success=True,
            bio=generated_bio,
            word_count=quality["word_count"],
            quality_score=quality["quality_score"],
            issues=quality["issues"],
            generated_at=datetime.utcnow()
        )

    except Exception as e:
        logger.error(f"Bio generation failed for {request.name}: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Failed to generate professional bio. Please try again later."
        )