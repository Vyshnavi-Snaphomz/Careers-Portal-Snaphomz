import os
from pymongo import MongoClient
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)
db = client["rag_db"]
collection = db["knowledge_base"]

#Hugging face
embedder = SentenceTransformer("all-MiniLM-L6-v2")

def get_relevant_chunks(query, top_k=3, num_candidates=10):
    """ Returns top_k most similar chunks from MongoDB for a given query. """
    query_vector = embedder.encode(query).tolist()
    
    pipeline = [
        {
            "$vectorSearch": {
                "index": "vector_index",       
                "path": "embedding",           
                "queryVector": query_vector,   
                "numCandidates": num_candidates,  
                "limit": top_k
            }
        },
        {"$project": {"topic": 1, "subtopic":1, "content":1, "_id":0}}
    ]
    
    results = list(collection.aggregate(pipeline))
    return results


#Example
# query = "real-estate sales agent"
# top_chunks = get_relevant_chunks(query, top_k=3)

# for i, chunk in enumerate(top_chunks, 1):
#     print(f"Chunk {i}:")
#     print("Topic:", chunk["topic"])
#     print("Content:", chunk["content"][:200], "...\n")

