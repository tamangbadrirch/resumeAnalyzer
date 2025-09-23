from openai import OpenAI
client = OpenAI()

def embed_texts(texts):
    return [client.embeddings.create(input=t, model="text-embedding-ada-002").data[0].embedding for t in texts]