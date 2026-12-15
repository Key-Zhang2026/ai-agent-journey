# 📐 高中数学 AI 智能助教

一个基于 Python、Streamlit 和智谱 GLM 大模型构建的高中数学 AI 助教网页应用。

## ✨ 功能亮点

- 💬 **多轮对话记忆**：能理解上下文，连续追问不“失忆”
- 📝 **LaTeX 数学公式渲染**：分数、根号、上下标在电脑和手机端都能正常显示
- 🎭 **AI 角色切换**：温柔学姐 / 严厉特级教师 / 幽默同学
- 📁 **题库文件上传**：上传 `.txt` 数学题文件，一键批量解析
- 📥 **错题本导出**：把历史问答保存并下载为 Markdown 错题本
- 🛡️ **安全配置**：API Key 通过环境变量 / Streamlit Secrets 管理，不写入代码

## 🌐 在线体验

> 国内访问 Streamlit Cloud 可能需要稳定网络或代理。

https://ai-agent-journey-dravuyxiix9a8sknkqfwub.streamlit.app/

## 🛠️ 技术栈

- Python 3
- Streamlit
- OpenAI Python SDK（兼容智谱 GLM 接口）
- JSON 本地数据存储
- Git / GitHub
- Streamlit Community Cloud 部署

## 🚀 本地运行

### 1. 克隆仓库

```bash
git clone https://github.com/Key-Zhang2026/ai-agent-journey.git
cd ai-agent-journey
```

### 2. 创建并激活虚拟环境

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

### 3. 安装依赖

```powershell
python -m pip install -r requirements.txt
```

### 4. 配置 API Key

在系统中设置环境变量 `ZHIPU_API_KEY`，值为你的智谱开放平台 API Key。

### 5. 启动应用

```powershell
python -m streamlit run app.py
```

浏览器访问 `http://localhost:8501`。

## 📁 项目结构

```text
ai-agent-journey/
├── app.py                 # Streamlit 网页主程序
├── ai_helper.py           # AI 调用与错误处理
├── history_helper.py      # 历史记录读写与导出
├── requirements.txt       # Python 依赖清单
├── .gitignore             # Git 忽略规则
├── basics/                # 基础练习脚本归档
└── README.md              # 项目说明
```

## 🔐 安全说明

- 本项目不包含任何 API Key 明文。
- 请勿将自己的 `ZHIPU_API_KEY` 提交到 GitHub。
- 公网部署时，请在 Streamlit Cloud 的 Secrets 中配置 Key，并注意额度安全。

## 📌 后续计划

- [ ] 接入数据库，持久化保存错题
- [ ] 支持图片题目 OCR 识别
- [ ] 增加用户登录与权限管理
- [ ] 探索更多高中数学专题模块