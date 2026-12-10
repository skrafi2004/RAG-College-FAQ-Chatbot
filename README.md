# 🎓 RAG-Based College Dataset Chatbot

##  Project Overview

The RAG-Based College Dataset Chatbot is an AI-powered application that answers user questions using information stored in a college FAQ dataset.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from the dataset and generate accurate, context-based responses.

The chatbot avoids providing unsupported information. If an answer is unavailable in the dataset, it responds:

"I could not find this information in the provided dataset."

##  Project Objectives

- Build an intelligent question-answering chatbot.
- Retrieve relevant information from a structured dataset.
- Generate context-based answers using an LLM.
- Reduce incorrect or unsupported responses.
- Provide an interactive web interface.

##  Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Dataset loading and cleaning |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Groq API | LLM-based answer generation |
| Streamlit | Web application interface |
| CSV | Dataset storage |

##  System Architecture

1. User enters a question.
2. Sentence Transformer converts the question into an embedding.
3. FAISS searches for similar questions in the vector database.
4. Relevant records are retrieved.
5. Retrieved information is passed to the Groq LLM.
6. The LLM generates an answer using the provided context.
7. Streamlit displays the response.

##  Project Structure

```text
RAG-Dataset-Chatbot/
│
├── dataset/
│   └── college_faq.csv
│
├── app.py
├── chatbot.py
├── load_data.py
├── create_embeddings.py
├── build_vector_db.py
├── search_data.py
│
├── college_faq.index
├── documents.pkl
│
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd RAG-Dataset-Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API key

Create a `.env` file in the project directory.

Add:

```text
GROQ_API_KEY=your_groq_api_key
```

Never upload your API key to GitHub.

### 7. Build the vector database

```bash
python build_vector_db.py
```

### 8. Launch the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Sample Questions

| Question | Expected Answer |
|---|---|
| What courses are available? | BCA, MCA, MBA, BTech |
| Where is the college located? | Hyderabad, Telangana |
| Does the college provide accommodation? | Yes, hostel facilities are available |
| What is the library timing? | 9 AM to 6 PM |
| What is the college fee? | Information not available in the dataset |

## Key Features

- Semantic search using Sentence Transformers.
- Efficient similarity search using FAISS.
- Context-based answer generation using Groq.
- Rejection of unsupported questions.
- Interactive Streamlit chat interface.
- Suggested questions for users.
- Chat history and clear chat functionality.

## Future Enhancements

- Support for PDF and DOCX documents.
- Multiple dataset support.
- User authentication.
- Chat history storage.
- Improved retrieval accuracy.
- Deployment using Streamlit Community Cloud.

## Author

Developed as an academic project to demonstrate Retrieval-Augmented Generation, semantic search and AI-powered question answering.