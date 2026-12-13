from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env fil

from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

llm = ChatGoogleGenerativeAI(model= "gemini-3.5-flash-lite")

st.title("Ask Me")
st.markdown("Qna bot with langchain and gemini")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

query = st.chat_input("Ask a question?")
if query:
    st.session_state.messages.append({"role": "user","content": query})
    st.chat_message("user").markdown(query)
    res = llm.invoke(query)
    st.session_state.messages.append({"role": "Ai","content": res.content[0]["text"]})
    st.chat_message("Ai").markdown(res.content[0]["text"])


