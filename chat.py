import json
import requests
from sklearn.metrics.pairwise import cosine_similarity


# Create embedding
def create_embedding(text):

    r = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "bge-m3",
            "input": text
        }
    )

    return r.json()["embeddings"][0]


# Load embeddings
with open("embeddings.json", "r") as f:
    data = json.load(f)


# Ask question
question = input("Ask Question: ")


# Create question embedding
question_embedding = create_embedding(question)


# Compare similarities
scores = []

for chunk in data:

    similarity = cosine_similarity(
        [question_embedding],
        [chunk["embedding"]]
    )[0][0]

    scores.append((similarity, chunk))


# Sort best chunks
scores.sort(reverse=True, key=lambda x: x[0])


# Take top 3 chunks
top_chunks = scores[:5]


# Create context
context = ""

for score, chunk in top_chunks:

    context += chunk["text"] + "\n"


# Final prompt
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


# Send prompt to Ollama
r = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }
)


# Print final answer
answer = r.json()["response"]

print("\nAI Answer:\n")
print(answer)