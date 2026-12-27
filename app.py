import streamlit as st

st.title("🤖 Gini")

if "chat" not in st.session_state:
    st.session_state.chat = []

msg = st.chat_input("কিছু লিখুন...")

if msg:
    if "হ্যালো" in msg:
        reply = "হ্যালো! আমি Gini। কেমন আছেন?"
    else:
        reply = "আমি এখনো শিখছি।"
    st.session_state.chat.append(("user", msg))
    st.session_state.chat.append(("assistant", reply))

for who, text in st.session_state.chat:
    st.chat_message(who).write(text)
