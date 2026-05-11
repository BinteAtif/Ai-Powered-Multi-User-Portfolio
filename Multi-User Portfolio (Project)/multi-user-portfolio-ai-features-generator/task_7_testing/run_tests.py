import asyncio
import httpx
from loguru import logger

async def run_all_tests():
    async with httpx.AsyncClient(base_url="http://localhost:8001") as client:
        logger.info("🚀 Starting  AI Testing Suite...")
        
        # Test Bio Generator
        try:
            from tests.test_bio import test_bio_generator
            await test_bio_generator(client)
            logger.success("✅ Bio Generator Test Passed")
        except Exception as e:
            logger.error(f"❌ Bio Test Failed: {e}")

        # Test Project Description
        try:
            from tests.test_description import test_project_description
            await test_project_description(client)
            logger.success("✅ Project Description Test Passed")
        except Exception as e:
            logger.error(f"❌ Description Test Failed: {e}")

        logger.info("🎉 All tests completed!")

if __name__ == "__main__":
    asyncio.run(run_all_tests())