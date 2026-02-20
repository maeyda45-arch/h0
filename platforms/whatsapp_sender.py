import requests
from config import WHATSAPP_API_TOKEN, WHATSAPP_PHONE_ID, WHATSAPP_RECIPIENT

def send_whatsapp(message: str) -> bool:
    url = f"https://graph.facebook.com/v18.0/{WHATSAPP_PHONE_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_API_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": WHATSAPP_RECIPIENT,
        "type": "text",
        "text": {"body": message}
    }
    response = requests.post(url, headers=headers, json=payload)
    print(f"WhatsApp: {response.status_code}")
    return response.status_code == 200