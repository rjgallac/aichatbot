import streamlit as st
from langchain.llms import Ollama

# Initialize Ollama LLM
llm = Ollama(model="llama2")

st.title("AI Chatbot with LangChain, Ollama, and Streamlit")

user_input = st.text_input("You:")

if user_input:
    response = llm(user_input)
    st.markdown(f"**Bot:** {response}")
