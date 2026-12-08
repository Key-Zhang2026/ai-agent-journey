import streamlit as st
from ai_helper import ask_ai
from history_helper import save_to_history, load_history

st.write("测试公式：$x^2 - 3x + 2 = 0$")
st.write("测试复杂公式：$\\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}$")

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
if prompt := st.chat_input("请输入你的数学问题..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

        system_prompt = (
        f"你现在是一个{style}。请用高中生能听懂的语言解答以下问题。\n"
        f"【格式要求】：\n"
        f"1. 所有的数学公式必须使用 LaTeX 格式（行内用 $...$，独立用 $$...$$）。\n"
        f"2. 回答尽量简明扼要，分步骤列出，总字数不超过 300 字。\n"
        f"问题：{prompt}"
    )
    
    with st.chat_message("assistant"):
        with st.spinner("AI 正在思考..."):
            answer = ask_ai(system_prompt)
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
            
            # 将回答存入 session_state，以便在下方生成“保存”按钮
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