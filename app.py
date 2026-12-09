import streamlit as st
from ai_helper import ask_ai, ask_ai_with_history
from history_helper import save_to_history, load_history

st.set_page_config(page_title="高中数学 AI 助教", page_icon="📐")
st.title("📐 高中数学 AI 助教 v3.0")

# --- 侧边栏 ---
with st.sidebar:
    st.header("⚙️ 设置")
    style = st.selectbox(
        "选择 AI 的讲解风格：",
        ["耐心温柔的学姐", "严厉的高中特级教师", "幽默风趣的同学"]
    )
    
    st.divider()  # 画一条分割线
    st.header("📁 历史记录")
    
    # 展开面板：查看历史
    with st.expander("查看已保存的题目"):
        history = load_history()
        if not history:
            st.write("暂时没有记录。")
        else:
            for item in reversed(history):  # 倒序显示，最新的在最上面
                st.write(f"**问：** {item['question']}")
                st.info(f"**答：** {item['answer']}")
                st.write("---")

    if st.button("清空当前对话"):
        st.session_state.messages = []
        st.rerun()

# --- 聊天记录存储 ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# 显示历史消息
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- 聊天输入与回答 ---
# --- 聊天输入与回答 ---
if prompt := st.chat_input("请输入你的数学问题..."):
    # 1. 把用户的新问题加入记忆（session_state.messages）
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. 构造要发给 AI 的完整列表
    # 第一条永远是系统设定（System Prompt）
    api_messages = [
        {"role": "system", "content": f"你现在是一个{style}。所有的数学公式必须使用 LaTeX 格式输出。回答尽量简明扼要。"}
    ]
    # 把历史记忆里的对话，全部追加进去
    for msg in st.session_state.messages:
        api_messages.append({"role": msg["role"], "content": msg["content"]})

    # 3. 调用新函数
    with st.chat_message("assistant"):
        with st.spinner("AI 正在思考..."):
            answer = ask_ai_with_history(api_messages)
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
            
            st.session_state.last_q = prompt
            st.session_state.last_a = answer

# --- 保存按钮（只有提问后才显示） ---
if "last_q" in st.session_state:
    if st.button("💾 保存这道题到历史记录"):
        save_to_history(st.session_state.last_q, st.session_state.last_a)
        st.success("保存成功！请查看左侧历史记录。")
        # 保存后清除，防止重复点击
        del st.session_state.last_q
        del st.session_state.last_a