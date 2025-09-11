import os
from pymongo import MongoClient
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv 

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

DB_NAME = "rag_db"
COLLECTION_NAME = "knowledge_base"
TXT_FOLDER = "txts/"
CHUNK_SIZE = 300

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

embedder = SentenceTransformer("all-MiniLM-L6-v2")

def chunk_text(text, chunk_size=300):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunks.append(" ".join(words[i:i+chunk_size]))
    return chunks

for filename in os.listdir(TXT_FOLDER):
    if filename.endswith(".txt"):
        print(f"Processing {filename} ...")
        with open(os.path.join(TXT_FOLDER, filename), "r", encoding="utf-8") as f:
            text = f.read()
        
        chunks = chunk_text(text, CHUNK_SIZE)
        
        for chunk in chunks:
            embedding = embedder.encode(chunk).tolist()
            doc = {
                "topic": filename.replace(".txt", ""),
                "subtopic": "",
                "content": chunk,
                "embedding": embedding
            }
            collection.insert_one(doc)

print("Knowledge base successfully built from .txt files!")
