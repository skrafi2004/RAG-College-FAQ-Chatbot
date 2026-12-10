import streamlit as st
from chatbot import generate_answer


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="College AI Chatbot",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #10172a, #1e1b4b);
    color: #ffffff;
}

/* Main heading */
.main-title {
    text-align: center;
    color: #a78bfa;
    font-size: 40px;
    font-weight: bold;
    margin-top: 10px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 17px;
    margin-bottom: 25px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

/* Chat messages */
.stChatMessage {
    background-color: #273449;
    border-radius: 15px;
    border: 1px solid #475569;
    padding: 15px;
    margin-bottom: 12px;
}

/* Chat input */
.stChatInput textarea {
    background-color: #1e293b;
    color: white;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #6d28d9, #9333ea);
    color: white;
    border-radius: 12px;
    border: none;
    padding: 12px 18px;
    font-weight: bold;
}

/* Button hover */
.stButton > button:hover {
    background: linear-gradient(90deg, #8b5cf6, #c084fc);
    color: white;
    border: none;
}

/* Dividers */
hr {
    border-color: #475569;
}

/* Headings */
h1, h2, h3 {
    color: #c4b5fd;
}

/* General text */
p {
    color: #e2e8f0;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# INITIALIZE CHAT HISTORY
# --------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.title("🎓 College AI")

    st.write("RAG-Based Dataset Chatbot")

    st.divider()

    st.subheader("About Project")

    st.write(
        "This chatbot uses Retrieval-Augmented Generation "
        "to answer questions using information from "
        "the college FAQ dataset."
    )

    st.divider()

    st.subheader("Technologies")

    st.write("🐍 Python")
    st.write("🧠 Sentence Transformers")
    st.write("🔍 FAISS Vector Database")
    st.write("🤖 Groq LLM")
    st.write("🌐 Streamlit")

    st.divider()

    st.caption("College FAQ Assistant | 2026")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# --------------------------------
# MAIN HEADING
# --------------------------------

st.markdown(
    '<div class="main-title">🎓 College FAQ Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your AI-powered assistant for college information'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------
# SUGGESTED QUESTIONS
# --------------------------------

st.subheader("💡 Suggested Questions")

col1, col2, col3 = st.columns(3)

suggested_question = None

with col1:

    if st.button("📚 Available Courses", use_container_width=True):
        suggested_question = "What courses are available?"

with col2:

    if st.button("📍 College Location", use_container_width=True):
        suggested_question = "Where is the college located?"

with col3:

    if st.button("🏠 Hostel Facilities", use_container_width=True):
        suggested_question = "Does the college provide accommodation?"


# --------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------
# CHAT INPUT
# --------------------------------

question = st.chat_input("💬 Type your question here...")


# --------------------------------
# PROCESS USER QUESTION
# --------------------------------

if suggested_question or question:

    if suggested_question:
        user_question = suggested_question
    else:
        user_question = question

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    # Generate chatbot response
    with st.chat_message("assistant"):

        with st.spinner("🔍 Searching the college dataset..."):

            try:
                answer = generate_answer(user_question)
                st.markdown(answer)

            except Exception as error:
                answer = "Sorry, something went wrong. Please try again."
                st.error(answer)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })