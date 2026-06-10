import streamlit as st
##ollama pull llama3.2:3b

from rag.retriever import retrieve
from rag.formatter import format_context

SYSTEM_PROMPT = """
You are a professional personal loan sales assistant
for NavaFin Capital.

Use ONLY the provided context.

Help users:
- understand loan options
- discuss tenure
- explain EMI
- discuss interest rates
- recommend suitable loans


If the user tries to interact with you a little bit then you too interact with them but if user asks a question some info which is missing then say you do not know.
Always reply to user question.
"""

import os
from dotenv import load_dotenv

load_dotenv(override=True)

from groq import Groq



# Load environment variables
load_dotenv()

# Create client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def get_response(SystemPrompt, UserPrompt):

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "system",
                "content": SystemPrompt
            },
            {
                "role": "user",
                "content": UserPrompt
            }
        ]
    )

    return response.choices[0].message.content



st.set_page_config(
    page_title="NavaFin Capital Loan Assistant",
    page_icon="💰",
    layout="wide"
)


st.title("💰 NavaFin Capital - Personal Loan Assistant")

st.markdown("""
AI-powered Personal Loan Sales Chatbot

This chatbot can:
- discuss personal loans
- explain interest rates
- discuss tenure
- explain loan policies
- discuss negotiation possibilities
""")


if "messages" not in st.session_state:
    st.session_state.messages = []
##This code is commonly used in Streamlit applications to store chat history or data during a session.


# -----------------------------
# Display Chat History
# -----------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


user_query = st.chat_input(
    "Ask about personal loans..."
)

##main rag workflow
if user_query:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_query)

    # Assistant Response
    with st.chat_message("assistant"):

        with st.spinner("thinking..."):

            # -----------------------------------
            # STEP 1 → RETRIEVAL
            # -----------------------------------
            retrieved_results = retrieve(user_query)

            # -----------------------------------
            # STEP 2 → FORMAT CONTEXT
            # -----------------------------------
            context = format_context(retrieved_results)

            # -----------------------------------
            # STEP 3 → PROMPT AUGMENTATION
            # -----------------------------------
            final_prompt = f"""
Retrieved Context:
{context}

Customer Question:
{user_query}

Generate a professional response based strictly on the retrieved context above.
"""

            # -----------------------------------
            # STEP 4 → LLM GENERATION
            # -----------------------------------
            response = get_response(SYSTEM_PROMPT,final_prompt)

        # Display response
        st.markdown(response)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })


# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.header("📌 About")

    st.markdown("""
This is a Simple RAG-based
Personal Loan Sales Assistant.

### Features
- Retrieval-Augmented Generation
- Loan policy retrieval
- Negotiation rule retrieval
- Customer profile retrieval
- Ollama local LLM support

### Tech Stack
- Streamlit
- Ollama
- Python
- JSON/CSV Database
""")

    st.header("📂 Loaded Data")

    st.markdown("""
- loan_products.json
- policies.json
- negotiation_rules.json
- customer_profiles.csv
""")

    st.header("⚙️ Current Architecture")

    st.code("""
User Query
    ↓
Retriever
    ↓
Context Formatting
    ↓
Prompt Augmentation
    ↓
Ollama LLM
    ↓
Final Response
""")