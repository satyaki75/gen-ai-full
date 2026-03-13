import streamlit as st
import requests

st.title("Simple RAG Chat")

question = st.text_input("Ask a question")

if st.button("Submit"):

    response = requests.post(
        "http://127.0.0.1:8000/ask",
        json={"question": question}
    )

    if response.status_code == 200:
        st.write(response.json()["answer"])
    else:
        st.write("Error from API")