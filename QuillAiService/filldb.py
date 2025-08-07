import os
import chromadb
import openai
import tiktoken
from uuid import uuid4
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction
from dotenv import load_dotenv

load_dotenv()

# ==== CONFIG ====
TEXT_DIR = "FillDbByTxt"
CHROMA_DIR = "chroma_db"
COLLECTION_NAME = "openai_collection"
CHUNK_SIZE = 300  # token ต่อ chunk
CHUNK_OVERLAP = 50

openai.api_key = os.getenv("OPENAI_API_KEY")  # ใส่ API key ใน env หรือ os.environ

# ==== Embed function ====
embedding_func = OpenAIEmbeddingFunction(
    api_key=openai.api_key,
    model_name="text-embedding-3-small"
)

# ==== Tokenizer ====
tokenizer = tiktoken.encoding_for_model("text-embedding-3-small")

def split_by_tokens(text, chunk_size=300, overlap=50):
    tokens = tokenizer.encode(text)
    chunks = []
    start = 0
    while start < len(tokens):
        end = start + chunk_size
        chunk = tokenizer.decode(tokens[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

# ==== Chroma client ====
client = chromadb.PersistentClient(path=CHROMA_DIR)

existing_collections = client.list_collections()  # list of collection names (strings)

if COLLECTION_NAME in existing_collections:
    collection = client.get_collection(name=COLLECTION_NAME, embedding_function=embedding_func)
else:
    collection = client.create_collection(name=COLLECTION_NAME, embedding_function=embedding_func)

# ==== Ingest files ====
for filename in os.listdir(TEXT_DIR):
    if not filename.endswith(".txt"):
        continue

    filepath = os.path.join(TEXT_DIR, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    chunks = split_by_tokens(content, CHUNK_SIZE, CHUNK_OVERLAP)

    success_count = 0
    for i, chunk in enumerate(chunks):
        if not chunk.strip():
            continue  # ข้าม chunk ว่าง

        chunk_id = str(uuid4())

        try:
            collection.add(
                documents=[chunk],
                metadatas=[{
                    "filename": filename,
                    "chunk_index": i
                }],
                ids=[chunk_id]
            )
            success_count += 1

        except Exception as e:
            print(f"❌ Error adding chunk {i} in {filename}: {e}")

    print(f"✅ {filename}: เพิ่มได้ {success_count}/{len(chunks)} chunks")

print("🎉 เสร็จสิ้น: เพิ่มข้อมูลแบบใช้ OpenAI API + Token-aware chunking แล้ว")
