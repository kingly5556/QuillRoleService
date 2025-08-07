
# rag/db.py
import os
from dotenv import load_dotenv
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

# โหลด environment variables
load_dotenv()

# ตรวจสอบค่า CHROMA_DB_DIR
db_dir = os.getenv("CHROMA_DB_DIR", "./db")
print("✅ CHROMA_DB_DIR =", db_dir)

# กำหนดโมเดล embedding
embedding_function = SentenceTransformerEmbeddingFunction(
    model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# สร้าง client ChromaDB (จะใช้ CHROMA_DB_DIR โดยอัตโนมัติบน v1.x)
client = chromadb.PersistentClient(path=db_dir)

# สร้างหรือโหลด collection ชื่อ "rag"
collection = client.get_or_create_collection(
    name="rag",
    embedding_function=embedding_function
)
