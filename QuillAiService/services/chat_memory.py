import os
import json
import openai
from chromadb import PersistentClient
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction
from dotenv import load_dotenv
load_dotenv()  # โหลดจาก .env

openai.api_key = os.getenv("OPENAI_API_KEY")

if not openai.api_key:
    raise ValueError("❌ ไม่พบ OPENAI_API_KEY ใน environment!")

class RAGEngine:
    def __init__(self, chroma_dir="chroma_db", collection_name="openai_collection"):
        """
        Initialize the RAGEngine.
        - ตั้งค่า OpenAI API Key
        - สร้าง PersistentClient สำหรับ ChromaDB
        - โหลด embedding function
        - โหลด collection จาก ChromaDB
        - โหลด personality ทั้งหมดจากไฟล์ JSON
        """

        self.client = PersistentClient(path=chroma_dir)
        self.embedding_func = OpenAIEmbeddingFunction(
            api_key=openai.api_key,
            model_name="text-embedding-3-small"
        )
        self.collection = self.client.get_collection(
            "openai_collection",
            embedding_function=self.embedding_func
        )
        # Load personalities from JSON once
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        json_path = os.path.join(base_path, "data", "personalities.json")
        self.personalities = []
        if os.path.exists(json_path):
            with open(json_path, "r", encoding="utf-8") as f:
                self.personalities = json.load(f)

    def get_all_personalities(self):
        """
        คืนค่ารายชื่อบุคลิกทั้งหมดจาก personalities.json
        :return: รายชื่อบุคลิก (list of str)
        """
        return [p["name"] for p in self.personalities]

    def get_personality_by_name(self, name: str):
        """
        ค้นหา personality object จากชื่อ
        :param name: ชื่อบุคลิก
        :return: personality dict หรือ None ถ้าไม่พบ
        """
        for p in self.personalities:
            if p["name"] == name:
                return p
        return None

    def analyze(self, personality_name: str, content_to_analyze: str):
        """
        วิเคราะห์เนื้อหาด้วยมุมมองของบุคลิกที่เลือก (แบบ non-stream)
        - สร้าง system prompt จาก personality (ถ้ามีใน json)
        - สร้าง user prompt
        - เรียก OpenAI Chat Completion
        :param personality_name: ชื่อบุคลิก
        :param content_to_analyze: เนื้อหาที่ต้องการวิเคราะห์
        :return: dict ผลลัพธ์การวิเคราะห์
        """
        # ดึง system prompt ที่สอดคล้องกับบุคลิก
        personality = self.get_personality_by_name(personality_name)
        if personality:
            system_prompt = f"ชื่อ: {personality_name}\nบุคลิก: {personality['traits']}\nมุมมอง: {'; '.join(personality['perspective'])}"
        else:
            system_prompt = "ผู้ช่วยวิเคราะห์"

        # สร้าง user prompt สำหรับ GPT
        user_prompt = f"""
ผู้ใช้ต้องการให้วิเคราะห์เนื้อหาต่อไปนี้ด้วยบุคลิก: {personality_name}

เนื้อหา:
{content_to_analyze}

กรุณาวิเคราะห์เนื้อหานี้ในมุมมองของบุคลิกดังกล่าว
"""

        response = openai.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.5,
            max_tokens=1000,
        )

        return {
            "personality": personality_name,
            "system_prompt": system_prompt,
            "input_text": content_to_analyze,
            "answer": response.choices[0].message.content.strip()
        }

    def analyze_stream(self, personality_name: str, content_to_analyze: str):
        """
        วิเคราะห์เนื้อหาด้วยมุมมองของบุคลิกที่เลือก (stream ตอบกลับทีละ chunk)
        """
        personality = self.get_personality_by_name(personality_name)
        if personality:
            system_prompt = f"ชื่อ: {personality_name}\nบุคลิก: {personality['traits']}\nมุมมอง: {'; '.join(personality['perspective'])}"
        else:
            system_prompt = "ผู้ช่วยวิเคราะห์"

        user_prompt = f"""
ผู้ใช้ต้องการให้วิเคราะห์เนื้อหาต่อไปนี้ด้วยบุคลิก: {personality_name}

เนื้อหา:
{content_to_analyze}

กรุณาวิเคราะห์เนื้อหานี้ในมุมมองของบุคลิกดังกล่าว
"""

        response = openai.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.5,
            max_tokens=1000,
            stream=True,
        )

        for chunk in response:
            delta = getattr(chunk.choices[0].delta, "content", None)
            if delta:
                yield delta
