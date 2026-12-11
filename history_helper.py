import json
import os

FILE_NAME = "history.json"

def save_to_history(question, answer):
    # 1. 如果文件存在，先读出旧数据；如果不存在，就建一个空列表
    history = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            history = json.load(f)
    
    # 2. 把新的问答做成字典，追加到列表里
    record = {"question": question, "answer": answer}
    history.append(record)
    
    # 3. 把整个列表写回文件
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

def load_history():
    # 读取所有历史记录，如果没有文件就返回空列表
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)

def export_history_to_markdown():
    history = load_history()
    if not history:
        return "暂无历史记录。"
    
    # 开始排版
    md_text = "# 📐 我的高中数学错题本\n\n"
    md_text += "> 本文档由 AI 助教自动生成。\n\n"
    
    # 用 enumerate 循环，i 表示题号（从 1 开始）
    for i, item in enumerate(history, 1):
        md_text += f"## 题目 {i}\n"
        md_text += f"**📝 提问：** {item['question']}\n\n"
        md_text += f"**💡 解答：**\n{item['answer']}\n\n"
        md_text += "---\n\n"  # 分割线
        
    return md_text