from sentence_transformers import SentenceTransformer
from load_data import load_dataset

# Load dataset
df = load_dataset()

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Convert questions and answers into text
documents = (
    df["question"] + " " + df["answer"]
).tolist()

# Generate embeddings
embeddings = model.encode(documents)

print("Embeddings generated successfully!")

print("Number of documents:", len(documents))
print("Embedding shape:", embeddings.shape)