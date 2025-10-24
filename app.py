import streamlit as st
from ollama import Ollama

client = Ollama()
st.title("Streamlit + Ollama Demo")
query = st.text_input("Ask Ollama something:")
if query:
    st.write(client.query("llama2", query))
