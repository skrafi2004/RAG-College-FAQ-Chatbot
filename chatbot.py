import os
from groq import Groq
from dotenv import load_dotenv
from search_data import search_documents

# Load API key from .env file
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_answer(question):

    # Retrieve relevant information from FAISS
    context = search_documents(question)

    context_text = "\n".join(context)

    # Prepare prompt
    prompt = f"""
You are a college FAQ chatbot.

Answer the question using ONLY the information
available in the provided context.

If the answer is not available, respond exactly:
I could not find this information in the provided dataset.

Do not use your general knowledge.
Do not invent information.

Context:
{context_text}

Question:
{question}

Answer:
"""

    # Generate response using Groq
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content


# Run chatbot in terminal
if __name__ == "__main__":

    while True:

        question = input("\nAsk your question (type exit to stop): ")

        if question.lower() == "exit":
            print("Chatbot stopped.")
            break

        answer = generate_answer(question)

        print("\nChatbot:", answer)