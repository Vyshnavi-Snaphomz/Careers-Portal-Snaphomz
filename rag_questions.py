import os
from openai import OpenAI
from dotenv import load_dotenv
from rag_query import get_relevant_chunks
from pymongo import MongoClient
from datetime import datetime

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MONGO_URI = os.getenv("MONGO_URI")

mongo_client = MongoClient(MONGO_URI)
db = mongo_client["rag_db"]
questions_collection = db["questions"]


def generate_questions(query, num_questions=5):
    #Fetch top 4 relevant chunks from knowledge base
    chunks = get_relevant_chunks(query, top_k=4)
    
    #Combine all chunk text into one string (to feed into OpenAI prompt)
    context = "\n".join([chunk["content"] for chunk in chunks])

    #prompt for generating MCQs
    prompt = f"""
    You are an exam question generator.
    Based on the following context, create {num_questions} multiple-choice aptitude questions.
    Each question must have 4 options (A, B, C, D) and indicate the correct answer.

    Context:
    {context}

    Format:
    Q1. <question>
    A. ...
    B. ...
    C. ...
    D. ...
    Answer: <option>
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini", 
        messages=[
            {"role": "system", "content": "You generate exam questions with answers."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.7
    )

    questions_text = response.choices[0].message.content

    #Store in MongoDB
    doc = {
        "query": query,
        "generated_questions": questions_text,
        "context_used": chunks,
        "created_at": datetime.utcnow()
    }
    questions_collection.insert_one(doc)
    return questions_text


if __name__ == "__main__":
    query = "real_estate sales agent" 
    questions = generate_questions(query, num_questions=3)

    # Print generated questions
    print("Generated Questions:\n")
    print(questions)
    print("\nQuestions saved to MongoDB!")



