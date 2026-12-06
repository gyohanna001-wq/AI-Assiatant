# 🤖 AI Research Assistant – Multi-Agent Research System

## 📌 About the Project

The **AI Research Assistant** is a Python-based project that uses artificial intelligence and multiple specialized agents to research topics, fact-check information, and generate organized research reports.

The project uses a locally running AI model through **Ollama**, searches the web using **DuckDuckGo**, and uses **Pydantic** to structure the final research report.

Instead of having one AI perform every task, this project separates the work into three different agents:

1. **Researcher Agent** – Searches the internet and gathers information about a given topic.
2. **Fact Checker Agent** – Reviews the research notes, corrects unsupported claims, and checks accuracy.
3. **Writer Agent** – Turns the verified information into a structured research report.

## ✨ Features

- 🔎 **Web Searching:** Uses DuckDuckGo to find relevant information.
- 🧠 **AI Research:** Uses Ollama to generate research notes.
- ✅ **Fact Checking:** Reviews information and removes unsupported claims.
- 📝 **Report Generation:** Produces organized research reports.
- 📋 **Structured Output:** Uses Pydantic to organize reports into specific fields.
- 💻 **Local AI Model:** Runs an AI model locally through Ollama.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Ollama | Runs the local AI model |
| Llama 3.2 | AI language model |
| DuckDuckGo Search (DDGS) | Web searching |
| Pydantic | Structured data validation |

## 📂 Project Structure

```text
AI-Research-Assistant/
│
├── main.py
│
└── README.md
```

## ⚙️ Installation Guide

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

Make sure Python is added to your system PATH during installation.

### Step 2: Install Ollama

Download Ollama from:

https://ollama.com/

Follow the installation instructions for your operating system.

### Step 3: Download the AI Model

Open your terminal and run:

```bash
ollama pull llama3.2
```

This downloads the Llama 3.2 model.

### Step 4: Install the Required Libraries

Open your terminal inside your project folder and run:

```bash
pip install ollama ddgs pydantic
```

### Step 5: Create Your Python File

Create a file named:

```text
main.py
```

Copy your Python code into this file.

### Step 6: Run the Project

Make sure Ollama is running, then execute:

```bash
python main.py
```

## 🧠 How the AI Agents Work

### 1. Researcher Agent

The Researcher Agent searches the internet using DuckDuckGo.

It collects up to five search results and sends the information to the Ollama AI model.

Its job is to gather information and create detailed research notes.

### 2. Fact Checker Agent

The Fact Checker Agent receives the research notes.

It reviews the information, identifies unsupported claims, and attempts to correct inaccurate information.

Its goal is to produce cleaner, more reliable research notes.

**Note:** AI fact-checking is not guaranteed to be accurate. Important claims should also be checked against reliable original sources.

### 3. Writer Agent

The Writer Agent takes the verified research notes and creates a structured report.

The report contains three main sections:

- **Title:** The title of the research report.
- **Summary:** A short explanation of the topic.
- **Bullet Points:** Important information organized into a list.

Pydantic validates the final report to ensure it follows the expected structure.

## 📊 Research Report Format

The project uses this Pydantic model:

```python
class ResearchReport(BaseModel):
    title: str
    summary: str
    bullet_points: list[str]
```

This ensures the generated report follows a consistent format.

## 🎯 Project Goals

The main goals of this project are to:

- Learn how AI agents work together.
- Understand how to connect Python with a local AI model.
- Practice web searching with Python.
- Explore automated research and fact-checking.
- Learn how to structure AI-generated information.
- Improve Python object-oriented programming skills.

## 🚀 Future Improvements

Possible improvements for future versions include:

- Creating a graphical user interface (GUI).
- Allowing users to save research reports as PDF files.
- Adding more search results.
- Including clickable source links.
- Adding additional AI agents.
- Improving fact-checking with reliable sources.
- Allowing users to choose different AI models.

## 👨‍💻 Author

Created as a Python AI project to explore artificial intelligence, multi-agent systems, web searching, and automated research.

---

**Thank you for checking out my AI Research Assistant!**
