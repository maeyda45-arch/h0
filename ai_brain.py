import anthropic
from config import ANTHROPIC_API_KEY

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def generate_content(topic: str, platform: str, tone: str = "professional") -> str:
    platform_rules = {
        "linkedin": "Write a professional LinkedIn post, max 3000 chars, use relevant hashtags.",
        "gmail": "Write a professional email body (no subject line).",
        "whatsapp": "Write a short, casual WhatsApp message, max 500 chars.",
    }

    prompt = f"""
    Topic: {topic}
    Platform: {platform}
    Tone: {tone}
    Rule: {platform_rules.get(platform, '')}
    
    Generate the post now:
    """

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text