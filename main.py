import schedule
import time
from ai_brain import generate_content
from platforms.linkedin_sender import post_to_linkedin
from platforms.gmail_sender import send_gmail
from platforms.whatsapp_sender import send_whatsapp

def run_daily_posts():
    topic = "AI trends in 2025 and how businesses can adapt"

    # LinkedIn Post
    linkedin_content = generate_content(topic, "linkedin", tone="professional")
    post_to_linkedin(linkedin_content)

    # Gmail Newsletter
    email_content = generate_content(topic, "gmail", tone="informative")
    send_gmail(
        to="subscriber@example.com",
        subject="Your Daily AI Insight",
        body=email_content
    )

    # WhatsApp Update
    wa_content = generate_content(topic, "whatsapp", tone="casual")
    send_whatsapp(wa_content)

    print("✅ All posts sent!")

# Schedule it to run every day at 9 AM
schedule.every().day.at("09:00").do(run_daily_posts)

if __name__ == "__main__":
    print("🤖 AI Employee is running...")
    run_daily_posts()  # Run once immediately
    while True:
        schedule.run_pending()
        time.sleep(60)