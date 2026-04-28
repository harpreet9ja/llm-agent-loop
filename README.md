# 🧠 LLM To-Do Agent

A lightweight LLM-powered agent that solves problems by breaking them into a structured to-do list, executing each step via tool calls, and iterating until completion.

---

## 🚀 Overview

This project demonstrates how to build an **autonomous agent loop** using OpenAI function calling.

Instead of directly answering a question, the agent:

1. Creates a **plan (to-do list)**
2. Executes each step
3. Tracks progress
4. Stops only when the task is complete

---

## ⚙️ How It Works

- The LLM is prompted to:
  - Generate a list of steps using `create_todos`
  - Execute them one by one using `mark_complete`

- A loop keeps calling the LLM until:
  - No more tool calls are returned
  - Final answer is produced

---

## 🧩 Tools Used

### 1. `create_todos`

Creates a list of steps to solve the problem.

```json
{
  "todoList": ["step1", "step2", "..."]
}
```

---

### 2. `mark_complete`

Marks a step as completed.

```json
{
  "index": 0,
  "todoList": ["step1", "step2"]
}
```

---

## 🔁 Agent Loop

```python
while notDone:
    response = client.chat.completions.create(...)

    if finish_reason == "tool_calls":
        # Execute tools
        # Append tool response
    else:
        # Final answer
        break
```

---

## 🖥️ UI

Built using **Gradio ChatInterface** for interactive usage.

```python
gr.ChatInterface(chat).launch()
```

---

## 📦 Installation

```bash
git clone https://github.com/your-username/llm-todo-agent.git
cd llm-todo-agent
pip install -r requirements.txt
```

---

## 🔑 Setup

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run

```bash
python app.py
```

---

## 💡 Example Flow

User asks:

> Solve a problem

Agent:

- Creates todos ✅
- Executes each step 🔄
- Marks them complete ✔️
- Returns final answer 🎯

---

## ⚠️ Key Insight

Even if the LLM **generates a full answer early**, the agent:

- Ignores it
- Follows **tool calls as control flow**

---

## 🛠️ Tech Stack

- Python
- OpenAI API (function calling)
- Gradio
- PyPDF2 (optional extension)
- Colorama (CLI output styling)

---

---

## 📄 License

MIT License
