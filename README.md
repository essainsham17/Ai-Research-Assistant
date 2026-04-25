# 🔬 Multi-Agent AI Research Assistant

A production-grade AI research assistant powered by 3 collaborative AI agents.

## 🚀 Live Demo
[Try it on Hugging Face Spaces](https://huggingface.co/spaces/essainsham/ai-research-assistant)

## 🏗️ Architecture
- 🧠 Planner Agent → breaks topic into 3 focused sub-questions
- 🔍 Researcher Agent → searches live web for each sub-question
- ✍️ Writer Agent → synthesises everything into a structured report

## 🛠️ Tech Stack
| Layer | Technology |
|---|---|
| LLM | Groq + Llama 3.3 70B |
| Agent Framework | LangGraph + LangChain |
| Web Search | Tavily API |
| Frontend | Streamlit |
| Containerisation | Docker |
| Deployment | Hugging Face Spaces |
| Cost | $0 — entirely free stack |

## ⚙️ Run Locally
```bash
git clone https://github.com/essainsham17/ai-research-assistant
cd ai-research-assistant
pip install -r requirements.txt
streamlit run app.py
```

## 🔑 Getting Free API Keys
- Groq: console.groq.com
- Tavily: app.tavily.com

## 👤 Author
Essa Insham — AI/ML Engineer
