import asyncio
import os
from google import genai
from app.core.config import get_settings

async def main():
    settings = get_settings()
    print("API Key:", settings.google_api_key)
    print("Model:", settings.gemini_model)
    
    if not settings.google_api_key:
        print("No API Key configured.")
        return
        
    client = genai.Client(api_key=settings.google_api_key)
    try:
        print("Making async generate_content request...")
        response = await client.aio.models.generate_content(
            model=settings.gemini_model,
            contents="Hello, reply with 'test ok'."
        )
        print("Response text:", response.text)
    except Exception as e:
        print("Error encountered:", type(e), e)

if __name__ == "__main__":
    asyncio.run(main())
