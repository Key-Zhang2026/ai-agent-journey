import streamlit as st
from ai_helper import ask_ai

st.title("高中数学 AI 助教 v1.0")
st.write("输入数学问题，AI 为你解答。")

# 会话状态：用来记录聊天历史，防止网页刷新后内容消失
if "messages" not in st.session_state:
    st.session_state.messages = []

# 显示之前的聊天记录
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 网页底部的输入框
if prompt := st.chat_input("请输入你的数学问题..."):
    # 把用户的问题存入历史并显示
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 调用 AI，并把结果显示在网页上
    with st.chat_message("assistant"):
        with st.spinner("AI 正在思考..."):
            answer = ask_ai(prompt)
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})