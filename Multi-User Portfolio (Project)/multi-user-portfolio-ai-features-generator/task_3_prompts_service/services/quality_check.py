from loguru import logger
from task_3_prompts_service.services.ai_service import generate_content
from task_3_prompts_service.services.prompts import QUALITY_SYSTEM_PROMPT

# Common generic buzzwords to avoid in professional portfolios
GENERIC_WORDS = {
    "passionate", "hardworking", "dedicated", "motivated", "innovative", 
    "proven track record", "team player", "hard worker", "dynamic", 
    "synergistic", "results-driven", "self-motivated", "go-getter"
}

async def advanced_quality_check(text: str, content_type: str = "bio") -> dict:
    """
    Advanced Content Quality Check for Portfolio Content
    """
    issues = []
    score = 100

    if not text or len(text.strip()) < 50:
        issues.append("Content is too short or empty")
        score -= 40

    # Rule-based checks
    text_lower = text.lower()

    # Check for generic buzzwords
    found_generic = [word for word in GENERIC_WORDS if word in text_lower]
    for word in found_generic:
        issues.append(f"Contains generic buzzword: '{word}'")
        score -= 12

    # Length Check
    word_count = len(text.split())
    if content_type == "bio":
        if word_count < 150:
            issues.append("Bio is too short (should be 180-250 words)")
            score -= 25
        elif word_count > 320:
            issues.append("Bio is too long")
            score -= 15
    else:  # project description
        if word_count < 100:
            issues.append("Project description is too short")
            score -= 20

    # Achievement & Metrics Check
    if not any(char.isdigit() for char in text):
        issues.append("Consider adding metrics/achievements with numbers (e.g., 35%, 2x, etc.)")
        score -= 10

    # Technical Depth
    tech_keywords = ["python", "fastapi", "machine learning", "react", "mongodb", "api", "claude", "grok", "docker"]
    if not any(word in text_lower for word in tech_keywords):
        issues.append("Low technical depth - Add specific technologies")
        score -= 15

    # AI-powered Deep Check (Using Grok)
    try:
        ai_review = await generate_content(
            system_prompt=QUALITY_SYSTEM_PROMPT,
            user_prompt=f"Review this {content_type} for a professional portfolio:\n\n{text}",
            max_tokens=300,
            temperature=0.5
        )
        
        if "improve" in ai_review.lower() or "add" in ai_review.lower() or "avoid" in ai_review.lower():
            issues.append(f"AI Review Suggestion: {ai_review[:150]}...")
            score -= 10
    except:
        logger.warning("AI quality check fallback used")

    final_score = max(0, min(100, score))

    return {
        "passed": final_score >= 75,
        "quality_score": final_score,
        "issues": issues,
        "suggestions": ai_review if 'ai_review' in locals() else "Manual review recommended",
        "word_count": word_count
    }