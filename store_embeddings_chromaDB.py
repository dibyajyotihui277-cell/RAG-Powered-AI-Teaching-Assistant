import chromadb
import json

# Create ChromaDB client
client = chromadb.PersistentClient(path="embedding_chroma_DB")

# Create collection (database table)
collection = client.create_collection(
    name="course_chunks"
)

# Open embeddings.json
with open("embeddings.json", "r") as f:
    data = json.load(f)

print("Storing embeddings into ChromaDB...\n")

# Loop through all chunks
for chunk in data:

    collection.add(

        # Unique id
        ids=[str(chunk["chunk_id"])],

        # Embedding vector
        embeddings=[chunk["embedding"]],

        # Original text
        documents=[chunk["text"]],

        # Extra info
        metadatas=[{
            "audio_name": chunk["audio Name"],
            "start": chunk["start"],
            "end": chunk["end"]
        }]
    )

print("All embeddings stored successfully!")