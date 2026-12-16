import streamlit as st
from ai_helper import ask_ai, ask_ai_with_history
from history_helper import save_to_history, load_history, export_history_to_markdown

st.set_page_config(page_title="高中数学 AI 助教", page_icon="📐")
st.title("📐 高中数学 AI 助教 v3.0")

# --- 侧边栏 ---
with st.sidebar:
    st.header("⚙️ 设置")
    style = st.selectbox(
        "选择 AI 的讲解风格：",
        ["耐心温柔的学姐", "严厉的高中特级教师", "幽默风趣的同学"]
    )
    
    st.divider()
    st.header("📁 上传题库")
    # 添加文件上传组件，限制类型为 txt
    uploaded_file = st.file_uploader("上传包含数学题的 .txt 文件", type=["txt"])
    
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

        # --- 新增：下载错题本 ---
    # 只有存在历史记录时，才显示下载按钮
    if history:
        # 1. 把历史记录变成 Markdown 文本
        md_content = export_history_to_markdown()
        
        # 2. 用 Streamlit 的下载组件
        st.download_button(
            label="📥 下载错题本 (Markdown)",
            data=md_content,
            file_name="我的错题本.md",
            mime="text/markdown"
        )

    if st.button("清空当前对话"):
        st.session_state.messages = []
        st.rerun()

# --- 聊天记录存储 ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- 快捷题型按钮区 ---
st.write("💡 **快捷提问（点一下即可发送）：**")

row1_col1, row1_col2 = st.columns(2)
row2_col1, row2_col2 = st.columns(2)
row3_col1, row3_col2 = st.columns(2)

if row1_col1.button("📐 解一元二次方程", use_container_width=True):
    st.session_state.quick_prompt = "请用高中生能听懂的语言讲解一元二次方程的求根公式，并给一个具体例题。"
    st.rerun()

if row1_col2.button("📈 求函数最值", use_container_width=True):
    st.session_state.quick_prompt = "请总结高中求二次函数最值的方法，并给一个例题。"
    st.rerun()

if row2_col1.button("🔄 判断奇偶函数", use_container_width=True):
    st.session_state.quick_prompt = "请讲解如何判断函数的奇偶性，并举两个例子。"
    st.rerun()

if row2_col2.button("⚖️ 基本不等式", use_container_width=True):
    st.session_state.quick_prompt = "请讲解基本不等式及其取等条件，并给一个例题。"
    st.rerun()

if row3_col1.button("📊 等差数列求和", use_container_width=True):
    st.session_state.quick_prompt = "请讲解等差数列求和公式，并给一个例题。"
    st.rerun()



# 显示历史消息
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- 聊天输入与回答 ---
# --- 聊天输入与回答 ---
# --- 统一处理提问：快捷按钮或聊天输入框 ---
user_prompt = None

# 1. 先检查“快捷按钮便签”里有没有问题
if "quick_prompt" in st.session_state:
    user_prompt = st.session_state.pop("quick_prompt")

# 2. 再检查底部聊天输入框
chat_prompt = st.chat_input("请输入你的数学问题...")
if chat_prompt:
    user_prompt = chat_prompt

# 3. 只要拿到了问题，就走统一的对话流程
if user_prompt:
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    api_messages = [
        {
            "role": "system",
            "content": (
                f"你现在是一个{style}。"
                "所有的数学公式必须使用 LaTeX 格式输出，行内用 $...$，独立公式用 $$...$$。"
                "严禁使用 \\( \\) 或 \\[ \\] 包裹公式。回答尽量简明扼要。"
            ),
        }
    ]
    for msg in st.session_state.messages:
        api_messages.append({"role": msg["role"], "content": msg["content"]})

    with st.chat_message("assistant"):
        with st.spinner("AI 正在思考..."):
            answer = ask_ai_with_history(api_messages)
            # 清洗公式分隔符，兼容手机和电脑端
            answer = answer.replace("\\(", "$").replace("\\)", "$")
            answer = answer.replace("\\[", "$$").replace("\\]", "$$")
            st.markdown(answer)

            st.session_state.messages.append({"role": "assistant", "content": answer})
            st.session_state.last_q = user_prompt
            st.session_state.last_a = answer

# --- 保存按钮（只有提问后才显示） ---
if "last_q" in st.session_state:
    if st.button("💾 保存这道题到历史记录"):
        save_to_history(st.session_state.last_q, st.session_state.last_a)
        st.success("保存成功！请查看左侧历史记录。")
        # 保存后清除，防止重复点击
        del st.session_state.last_q
        del st.session_state.last_a

# --- 处理上传的文件 ---
if uploaded_file is not None:
    # 1. 读取文件内容并解码成普通文本
    # 注意：Streamlit 读文件默认是字节流，需要用 decode("utf-8") 转成字符串
    file_content = uploaded_file.read().decode("utf-8")
    
    st.info(f"成功读取文件：{uploaded_file.name}，共 {len(file_content)} 个字符。")
    
    with st.expander("点击查看文件内容"):
        st.text(file_content)
        
    # 2. 构造发给 AI 的 Prompt（加入更严厉的格式约束）
    # 2. 构造发给 AI 的 Prompt（加入更严厉的格式约束）
    file_prompt = (
        f"你是一个数学助教。请解答以下文件中的题目。\n"
        f"【格式红线】：\n"
        f"1. 所有的数学公式**必须**用 `$` 或 `$$` 包裹。例如：$x^2$ 或 $$x = \\frac{{-b \\pm \\sqrt{{b^2-4ac}}}}{{2a}}$$\n"
        f"2. **禁止**使用 ```markdown 或 ```latex 代码块包裹整个公式，直接输出纯文本和公式。\n"
        f"3. **禁止**输出任何与解题无关的寒暄。\n\n"
        f"文件内容如下：\n{file_content}"
    )
    
    # 3. 点击按钮时调用 AI 解析
    if st.button("🚀 让 AI 解析这份题库"):
        with st.spinner("AI 正在拼命解题中，请稍候..."):
            # 调用无记忆版本的 ask_ai 即可，因为这是一次性处理
            answer = ask_ai(file_prompt)
            answer = answer.replace("\\(", "$").replace("\\)", "$")
            answer = answer.replace("\\[", "$$").replace("\\]", "$$")
            st.success("解析完成！")
            st.markdown(answer)