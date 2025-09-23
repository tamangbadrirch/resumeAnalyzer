from utils.embedding_utils import embed_texts
from utils.vector_db import store_and_search
from openai import OpenAI

client = OpenAI()

def run_agent(resume_text, job_desc):
    docs = [resume_text, job_desc]
    embeddings = embed_texts(docs)
    score, suggestions = store_and_search(embeddings)

    prompt = f"Resume:\n{resume_text}\n\nJob Description:\n{job_desc}\n\nSuggestions: {suggestions}"
    completion = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return completion.choices[0].message.content