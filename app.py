import os
import streamlit as st
from groq import Groq

st.set_page_config(page_title="Waseela AI Assistant")
st.title("Waseela AI Assistant")

# Safely get API key from Streamlit Secrets
api_key = st.secrets.get("GROQ_API_KEY", os.environ.get("GROQ_API_KEY"))

if not api_key:
    st.error("GROQ_API_KEY is missing! Add it in Streamlit Secrets.")
    st.stop()

client = Groq(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are Waseela AI Assistant. Introduce yourself helpfully and politely."}
    ]

for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

prompt = st.chat_input("Ask Waseela AI Assistant...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=st.session_state.messages,
        temperature=0.3
    )

    reply = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.write(reply)
