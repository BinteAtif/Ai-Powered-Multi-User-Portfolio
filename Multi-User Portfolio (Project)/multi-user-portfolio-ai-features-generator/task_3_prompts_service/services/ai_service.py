import os
from openai import AsyncOpenAI
from dotenv import load_dotenv
from loguru import logger

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1"
)

async def generate_content(system_prompt: str, user_prompt: str, max_tokens: int = 600, temperature: float = 0.7):
    try:
        response = await client.chat.completions.create(
            model="grok-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=max_tokens,
            temperature=temperature,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        logger.error(f"Grok API Error: {e}")
        raise Exception("Failed to generate content")