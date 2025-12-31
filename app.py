import streamlit as st
from chatbot import chat

st.set_page_config(page_title="Local Medical AI Chatbot")

st.title("🩺 Local Medical AI Chatbot (LLaMA 3.2)")
st.caption("Chạy hoàn toàn offline – chỉ dùng tài liệu PDF nội bộ")

question = st.text_input("Nhập câu hỏi y tế:")

if st.button("Hỏi"):
    if question.strip():
        answer = chat(question)
        st.markdown(answer)
    else:
        st.warning("Vui lòng nhập câu hỏi")
