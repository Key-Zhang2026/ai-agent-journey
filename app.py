import streamlit as st
from ai_helper import ask_ai

# 1. 设置网页标题和图标
st.set_page_config(page_title="高中数学 AI 助教", page_icon="📐")

st.title("📐 高中数学 AI 助教 v2.0")

# 2. 侧边栏：AI 角色切换
with st.sidebar:
    st.header("⚙️ 设置")
    style = st.selectbox(
        "选择 AI 的讲解风格：",
        ["耐心温柔的学姐", "严厉的高中特级教师", "幽默风趣的同学", "只说答案的冷酷机器"]
    )
    st.write(f"当前风格：**{style}**")
    
    # 加一个清空聊天记录的按钮
    if st.button("清空聊天记录"):
        st.session_state.messages = []
        st.rerun()

# 3. 聊天记录存储
if "messages" not in st.session_state:
    st.session_state.messages = []

# 显示历史消息
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 4. 聊天输入框与 AI 回复
if prompt := st.chat_input("请输入你的数学问题..."):
    # 显示用户提问
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 拼接带有“角色设定”的 Prompt
    system_prompt = f"你现在是一个{style}。请根据这个身份，回答学生的高中数学问题：{prompt}"
    
    # 显示 AI 回答
    with st.chat_message("assistant"):
        with st.spinner("AI 正在思考..."):
            answer = ask_ai(system_prompt)
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})