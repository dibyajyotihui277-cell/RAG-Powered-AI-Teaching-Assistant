import requests # talk to Ollama
import os # read files
import json # read chunk jsons
import pandas as pd # create dataframe


# Function to create embeddings
def create_embedding(text_list):

    # Send texts to Ollama embedding API
    r = requests.post(
        "http://localhost:11434/api/embed", 
        json={"model": "bge-m3",   # use bge-m3 embedding model
              "input": text_list   # Create embeddings for all chunk texts
        }
    )

    # Get embeddings from response
    embedding = r.json()["embeddings"] # Each chunk gets one embedding vector.

    return embedding


# Read all json chunk files
jsons = [f for f in os.listdir() if f.endswith(".json")] # Go inside "jsons" folder and show all files.


# Empty list to store all chunks
my_dicts = []

# Global chunk id
chunk_id = 0


# Loop through every json file
for json_file in jsons:

    # Open json file
    with open(json_file) as f:

        # Load json content
        content = json.load(f) # Read JSON file and convert it into Python dictionary/list.

    print(f"Creating Embeddings for {json_file}")


    # Create embeddings for all chunks
    embeddings = create_embedding(
        [c["text"] for c in content] # This extracts all chunk texts.
    )


    # Add embedding into every chunk
    for i, chunk in enumerate(content):

        # Add global chunk id
        chunk["chunk_id"] = chunk_id

        # Add embedding vector
        chunk["embedding"] = embeddings[i]

        # Increase chunk id
        chunk_id += 1

        # Store chunk
        my_dicts.append(chunk)

# Convert into dataframe
df = pd.DataFrame.from_records(my_dicts)

# Print dataframe
print(df)

# Save embeddings
df.to_json("embeddings.json", orient="records")

print("Embeddings saved")