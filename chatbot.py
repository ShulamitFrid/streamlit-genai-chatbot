from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

load_dotenv(".env") # load the API key from .env file instead of use os.environ['GROQ_API_KEY']

st.set_page_config(
    page_title="My First Chatbot", 
    page_icon="🤖",
    layout="centered"
    )
st.title("🤖 My First Chatbot :)")

if "history" not in st.session_state:
    st.session_state.history = []


for message in st.session_state.history:
    with st.chat_message(message["role"]): # according to what inside the () the emoji will change
        st.markdown(message["content"])


llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)       

user_prompt  = st.chat_input("Ask me everything...")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)   # print the user message in the chat window
    st.session_state.history.append({"role": "user", "content": user_prompt})

    response = llm.invoke(input = [{"role": "system", "content": "you are a helpful assistant."}, * st.session_state.history])
    assistant_responce = response.content

    st.chat_message("assistant").markdown(assistant_responce)