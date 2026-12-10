import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer
from load_data import load_dataset

# Load dataset
df = load_dataset()

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Embed only questions
questions = df["question"].tolist()

# Keep question and answer together
documents = (
    df["question"] + " " + df["answer"]
).tolist()

# Generate normalized embeddings
embeddings = model.encode(
    questions,
    normalize_embeddings=True
)

embeddings = np.array(embeddings).astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)

index.add(embeddings)

# Save database
faiss.write_index(index, "college_faq.index")

with open("documents.pkl", "wb") as file:
    pickle.dump(documents, file)

print("FAISS database created successfully!")
print("Total vectors stored:", index.ntotal)