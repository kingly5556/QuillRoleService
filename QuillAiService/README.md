# Quill_AiService

## คำอธิบายระบบ

Quill_AiService เป็นระบบ API ที่พัฒนาขึ้นเพื่อให้บริการตอบข้อความผ่าน AI โดยใช้โมเดล GPT-4 ของ OpenAI ระบบนี้ถูกออกแบบมาให้สามารถใช้งานได้ง่ายและมีโครงสร้างที่ชัดเจน โดยมีการจัดการเส้นทาง API, การเชื่อมต่อฐานข้อมูล และการทดสอบระบบอย่างครบถ้วน

### คุณสมบัติหลัก
- **API สำหรับการสนทนา**: รองรับการส่งข้อความและรับคำตอบจาก AI
- **การตรวจสอบสถานะระบบ**: มี endpoint สำหรับตรวจสอบสถานะของระบบ
- **การจัดการฐานข้อมูล**: ใช้ SQLite สำหรับจัดเก็บข้อมูล
- **การทดสอบระบบ**: มีการทดสอบทั้งในระดับหน่วย (unit test) และการทำงานแบบครบวงจร (end-to-end)

---

## การติดตั้งและการใช้งาน

### 1. การติดตั้ง
1. **โคลนโปรเจกต์**
   ```bash
   git clone <repository-url>
   cd QuillAiService
   ```

2. **ติดตั้ง dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **ตั้งค่าคีย์ API**
   - สร้างไฟล์ `.env` ในโฟลเดอร์โปรเจกต์
   - เพิ่มคีย์ OpenAI API:
     ```
     OPENAI_API_KEY=your_openai_api_key
     ```

4. **สร้างฐานข้อมูล**
   ```bash
   python -m sqlalchemy init
   ```

---

### 2. การรันระบบ
รันเซิร์ฟเวอร์ FastAPI:
```bash
uvicorn main:app --reload
```

ระบบจะพร้อมใช้งานที่ `http://127.0.0.1:8000`

---

### 3. การใช้งาน API

#### **1. ตรวจสอบสถานะระบบ**
- **Endpoint**: `/api/health`
- **Method**: `GET`
- **Response**:
  ```json
  {
    "status": "ok",
    "message": "Service is running smoothly."
  }
  ```

#### **2. สนทนากับ AI**
- **Endpoint**: `/api/chat`
- **Method**: `POST`
- **Request Body**:
  ```json
  {
    "message": "ข้อความของคุณ"
  }
  ```
- **Response**:
  ```json
  {
    "response": "คำตอบจาก AI"
  }
  ```

---

## โครงสร้างโปรเจกต์

```
QuillAiService/
├── db/
│   ├── database.py        # การตั้งค่าฐานข้อมูล
│   ├── models.py          # โมเดลฐานข้อมูล
├── routers/
│   ├── analys_rout.py     # เส้นทาง API
├── schema/
│   ├── chat.py            # Schema สำหรับ API
├── services/
│   ├── analysService.py   # บริการสำหรับเรียกใช้งาน AI
├── tests/
│   ├── test_api.py        # การทดสอบ API
│   ├── test_integration.py# การทดสอบการทำงานร่วมกัน
│   ├── test_end_to_end.py # การทดสอบแบบครบวงจร
│   ├── conftest.py        # การตั้งค่าการทดสอบ
├── main.py                # จุดเริ่มต้นของระบบ
├── .env                   # ไฟล์ตั้งค่าคีย์ลับ
└── README.md              # คำอธิบายโปรเจกต์
```

---

## การทดสอบระบบ

### 1. รันการทดสอบ
ใช้คำสั่ง `pytest` เพื่อรันการทดสอบทั้งหมด:
```bash
pytest
```

### 2. ประเภทการทดสอบ
- **Unit Test**: ทดสอบฟังก์ชันหรือโมดูลเฉพาะ
- **Integration Test**: ทดสอบการทำงานร่วมกันระหว่างโมดูล
- **End-to-End Test**: ทดสอบการทำงานของระบบทั้งหมด

---

## การพัฒนาเพิ่มเติม

1. เพิ่มฟีเจอร์ใหม่ใน `routers/` และ `services/`
2. เพิ่มโมเดลฐานข้อมูลใน `db/models.py`
3. เพิ่มการทดสอบใน `tests/`

---

## ผู้พัฒนา
- **ชื่อทีม**: Quill AI Team
- **อีเมลติดต่อ**: support@quillai.com

curl -X POST http://localhost:8000/api/aichat ^
 -H "Content-Type: application/json" ^
 -d "{\"session_id\": \"abc123\", \"user_input\": \"ดีมากไหม?\"}"

curl -X POST http://localhost:8000/api/aichat ^
 -H "Content-Type: application/json" ^
 -d "{\"session_id\": \"abc123\", \"user_input\": \"อยู่ไหม\", \"content_chunk\": \"\"}"
