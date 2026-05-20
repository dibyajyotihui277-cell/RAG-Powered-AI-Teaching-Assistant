import chromadb
import requests


# CONNECT TO CHROMADB

client = chromadb.PersistentClient(
    path="embedding_chroma_DB"
)


# LOAD COLLECTION

collection = client.get_collection(
    name="course_chunks"
)


# FUNCTION TO CREATE QUESTION EMBEDDING

def create_embedding(text):

    r = requests.post(

        "http://localhost:11434/api/embed",

        json={
            "model": "bge-m3",
            "input": text
        }
    )

    embedding = r.json()["embeddings"][0]

    return embedding


# TAKE USER QUESTION

question = input("Ask Question: ")


# CREATE QUESTION EMBEDDING

question_embedding = create_embedding(question)


# SEARCH IN CHROMADB

results = collection.query(

    query_embeddings=[question_embedding],

    n_results=3
)


# GET TOP MATCHING DOCUMENTS

documents = results["documents"][0]


# CREATE CONTEXT

context = "\n".join(documents)


# CREATE FINAL PROMPT

prompt = f"""
You are an AI Teaching Assistant.

Answer ONLY from provided context.

If answer is not available, say:
"I could not find the answer in the course."

Context:
{context}

Question:
{question}
"""


# SEND PROMPT TO LLAMA3

r = requests.post(

    "http://localhost:11434/api/generate",

    json={

        "model": "llama3",

        "prompt": prompt,

        "stream": False
    }
)


# GET FINAL ANSWER

answer = r.json()["response"]


# PRINT FINAL ANSWER

print("\nAI Answer:\n")

print(answer)
