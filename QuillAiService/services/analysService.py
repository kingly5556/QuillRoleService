import os
import openai
from dotenv import load_dotenv

from dotenv import load_dotenv
load_dotenv()  # โหลดจาก .env

openai.api_key = os.getenv("OPENAI_API_KEY")

if not openai.api_key:
    raise ValueError("❌ ไม่พบ OPENAI_API_KEY ใน environment!")

def get_chat_response(messages) -> str:
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )
        return response.choices[0].message.content
    except Exception as e:
         return f"Error: {str(e)}"
     
def ask_gpt(question,context) -> str:
    prompt = f"Context:\n{context}\n\nQuestion:\n{question}"
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
            {"role": "system", "content": "คุณคือคนอ่านข้อมูลนิยาย แล้วตอบคำถามเกี่ยวกับนิยายให้ชัดเจน ตรงประเด็น และอิงจากเนื้อเรื่องเท่านั้น"},
            {"role": "user", "content": prompt},
        ],
        )
        
        return response.choices[0].message.content
    except Exception as e:
         return f"Error: {str(e)}"