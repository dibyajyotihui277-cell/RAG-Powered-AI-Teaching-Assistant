import json
import requests
from sklearn.metrics.pairwise import cosine_similarity


# Function to create embedding for user question
def create_embedding(text):

    r = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "bge-m3",
            "input": text
        }
    )

    return r.json()["embeddings"][0]


# Load embeddings.json
with open("embeddings.json", "r") as f:
    data = json.load(f)


# User question
question = input("Ask Question: ")


# Convert question into embedding
question_embedding = create_embedding(question)


# Compare question with all chunks
scores = []

for chunk in data:

    similarity = cosine_similarity(
        [question_embedding],
        [chunk["embedding"]]
    )[0][0]

    scores.append((similarity, chunk))


# Sort by highest similarity
scores.sort(reverse=True, key=lambda x: x[0])


# Show top 3 most relevant chunks
print("\nTop Matching Chunks:\n")

for score, chunk in scores[:3]:

    print("Similarity Score:", score)
    print("Audio Name:", chunk["audio Name"])
    print("Text:", chunk["text"])
    print("-" * 50)

