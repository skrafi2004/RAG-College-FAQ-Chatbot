import faiss
import pickle
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index("college_faq.index")

with open("documents.pkl", "rb") as file:
    documents = pickle.load(file)


def search_documents(query, top_k=3):

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    ).astype("float32")

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, i in zip(scores[0], indices[0]):

        if i != -1 and score >= 0.65:
            results.append(documents[i])

    return results


if __name__ == "__main__":

    question = input("Ask your question: ")

    results = search_documents(question)

    print("\nRelevant information found:\n")

    if results:
        for result in results:
            print("-", result)
    else:
        print("No relevant information found.")