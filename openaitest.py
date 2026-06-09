from groq import Groq
from config import apikey

client = Groq(api_key=apikey)

try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Introduce yourself as SiyaAI"}]
    )
    print("✅ SiyaAI connected successfully!")
    print(response.choices[0].message.content)
except Exception as e:
    print(f"❌ Connection failed: {e}")