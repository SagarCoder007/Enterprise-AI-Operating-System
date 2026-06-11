import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)

def generate_answer(question: str, context: str, model="gpt-4o") -> str:
    """Generates an answer using OpenAI based on the provided context."""
    system_prompt = (
        "You are an intelligent enterprise assistant. "
        "Answer the user's question based ONLY on the provided context. "
        "If the answer is not contained in the context, say 'I do not have information regarding this based on the provided documents.' "
        "Do not invent or hallucinate information."
    )
    
    user_prompt = f"Context:\n{context}\n\nQuestion: {question}"

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.0
    )
    
    return response.choices[0].message.content
