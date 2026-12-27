import streamlit as st
from google import genai

st.title("🤖 Gini")

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
models = ["gemini-3.8-flash", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]


def ask_gini(history):
    error = None
    for name in models:
        try:
            response = client.models.generate_content(
                model=name,
                contents=history,
                config={"system_instruction": "তোমার নাম Gini। সহজ বাংলায় উত্তর দাও।"},
            )
            return response.text
        except Exception as e:
            error = e
    raise error


if "chat" not in st.session_state:
    st.session_state.chat = []

for who, text in st.session_state.chat:
    st.chat_message(who).write(text)

msg = st.chat_input("কিছু লিখুন...")

if msg:
    st.chat_message("user").write(msg)

    history = []
    for who, text in st.session_state.chat + [("user", msg)]:
        role = "user" if who == "user" else "model"
        history.append({"role": role, "parts": [{"text": text}]})

    try:
        reply = ask_gini(history)
        st.chat_message("assistant").write(reply)
        st.session_state.chat.append(("user", msg))
        st.session_state.chat.append(("assistant", reply))
    except Exception as e:
        st.error(f"সমস্যা হয়েছে: {e}")
