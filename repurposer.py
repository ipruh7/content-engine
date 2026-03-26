import os
from groq import Groq
from dotenv import load_dotenv
from prompts import (
    SYSTEM_PROMPT,
    TWITTER_PROMPT,
    LINKEDIN_PROMPT,
    INSTAGRAM_PROMPT,
    EMAIL_PROMPT,
    YOUTUBE_SHORT_PROMPT,
    THREAD_PROMPT
)

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

PROMPT_MAP = {
    "Twitter Posts": TWITTER_PROMPT,
    "LinkedIn Post": LINKEDIN_PROMPT,
    "Instagram Caption": INSTAGRAM_PROMPT,
    "Email Newsletter": EMAIL_PROMPT,
    "YouTube Short Script": YOUTUBE_SHORT_PROMPT,
    "Twitter Thread": THREAD_PROMPT
}

def repurpose_content(content: str, platform: str, tone: str) -> str:
    if platform not in PROMPT_MAP:
        return "Error: Platform not supported"
    
    prompt_template = PROMPT_MAP[platform]
    user_prompt = prompt_template.format(content=content, tone=tone)
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Error generating content: {str(e)}"


def repurpose_all(content: str, tone: str) -> dict:
    results = {}
    
    for platform in PROMPT_MAP.keys():
        results[platform] = repurpose_content(content, platform, tone)
    
    return results