<h1 align="center">📚 AI Q&A RAG Chatbot (Gemini-based)</h1>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#installation">Installation</a> •
  <a href="#dependencies">Dependencies</a> •
  <a href="#running">Run Project</a> •
  <a href="#api">API Endpoints</a>
</p>

---

<h2 id="overview">🧠 Project Overview</h2>

This project is an **AI-powered Question & Answer chatbot** built using **Retrieval Augmented Generation (RAG)** and **Google Gemini**.

The system answers user questions **only from crawled website content first**. If the required information is not present in the local context, the chatbot **falls back to Gemini's general knowledge** and **does not return any sources**, ensuring transparency and avoiding hallucinated citations.

This project is designed to be:

* ✅ Beginner-friendly
* ✅ Cost-aware (Gemini free tier)

---

<h2 id="architecture">🏗️ Architecture</h2>

```
User Question
     ↓
SentenceTransformer Embedding
     ↓
FAISS Vector Search
     ↓
Relevant Chunks
     ↓
Gemini LLM
     ↓
Final Answer (+ Sources if grounded)
```

### Key Design Rules

* Gemini is used **only for answer generation**
* Embeddings are generated **locally**
* FAISS handles **fast similarity search**
* Sources are returned **only when answers are grounded**

---

<h2 id="installation">⚙️ Installation</h2>

### 1️⃣ Clone the repository

```bash
git clone [https://github.com/Sharifa26/QA-rag-bot.git](https://github.com/Sharifa26/llm-rag-bot.git)
cd QA-rag-bot
```

---

### 2️⃣ Install Python

* Python **3.10 or 3.11** recommended
* Download: [https://www.python.org/downloads/](https://www.python.org/downloads/)

Verify installation:

```bash
python --version
```

---

### 3️⃣ Create and activate virtual environment

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Mac / Linux**

```bash
source venv/bin/activate
```

---

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 5️⃣ Gemini API Setup

Create a `.env` file in the root directory:

```ini
GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

Create API key from:
👉 [https://ai.google.dev/](https://ai.google.dev/)

---

<h2 id="dependencies">📦 Dependencies & Why They Are Used</h2>

| Dependency                | Purpose         | Reason for Choice                             |
| ------------------------- | --------------- | --------------------------------------------- |
| **fastapi**               | API framework   | Fast, async, production-ready                 |
| **uvicorn**               | ASGI server     | Required to run FastAPI                       |
| **requests**              | HTTP requests   | Simple and reliable crawling                  |
| **beautifulsoup4**        | HTML parsing    | Clean and flexible text extraction            |
| **sentence-transformers** | Embeddings      | Free, local, high-quality semantic embeddings |
| **faiss-cpu**             | Vector database | Extremely fast similarity search              |
| **google-generativeai**   | Gemini LLM      | High-quality generation (free tier available) |
| **python-dotenv**         | Env variables   | Secure API key handling                       |
| **numpy**                 | Vector math     | Required for embeddings and FAISS             |

### Why Gemini?

* Free tier for learning and demos
* Strong reasoning and language quality
* Easy Python integration
* Industry-recognized LLM

---

<h2 id="running">▶️ Running the Project</h2>

Start the FastAPI server:

```bash
uvicorn api.server:app --reload
```

Server will run at:

```
http://127.0.0.1:8000
```

---

<h2 id="api">🚀 API Endpoints</h2>

### 🕷️ Crawl Website

| Method | Endpoint | Description               |
| ------ | -------- | ------------------------- |
| `POST` | `/crawl` | Crawl and index a website |

<details>
<summary>📌 Click to expand - Crawl Website Request</summary>

**Request**
```json     
curl --location 'http://127.0.0.1:8000/crawl' \
--header 'Content-Type: application/json' \
--data '{
  "input": "https://fastapi.tiangolo.com/"
}
'
```

**Response**

```json
{
  "status": "success",
  "message": "Crawling and indexing completed successfully. 🔥"
}

```
</details>

---

### 💬 Ask Question

| Method | Endpoint | Description    |
| ------ | -------- | -------------- |
| `POST` | `/ask`   | Ask a question |

<details>
<summary>📌 Click to expand - Ask Question Request</summary>

**Request**

```json
curl --location 'http://127.0.0.1:8000/ask' \
--header 'Content-Type: application/json' \
--data '{
  "question": "what is Ai ?"
}'
```

**Response**

```json
{
    "answer": "AI, or Artificial Intelligence, refers to the simulation of human intelligence in machines that are programmed to think and learn like humans. It is a broad field of computer science that aims to create systems capable of performing tasks that typically require human cognitive abilities, such as learning, problem-solving, decision-making, understanding language, and recognizing patterns....",
    "sources": []
}
```

**Response (with sources)**

```json
{
    "answer": "FastAPI is highly recommended for building a production Python API and is driving many automations and services such as our Virtual TAC Engineer....",
    "sources": [
        {
            "url": "https://fastapi.tiangolo.com/",
            "title": "FastAPI"
        },
        {
            "url": "https://fastapi.tiangolo.com/#fastapi",
            "title": "FastAPI"
        }
    ]
}
```

**Response (without sources)**

```json
{
    "answer": "FastAPI is highly recommended for building a production Python API and is driving many automations and services such as our Virtual TAC Engineer....",
    "sources": []
}
```

</details>


---

<h2 id="notes">🧠 Notes</h2>

* Gemini free tier allows **~20 requests/day**
* Caching is recommended for development
* Gemini is called **only once per request**
* No hallucinated sources are returned

---

<h2 id="contributing">👩‍💻 Contributing</h2>

**Sharifa Sheriff** ✨
📧 Email: [sharifasheriff26@gmail.com](mailto:sharifasheriff26@gmail.com)

---

<h2 align="center">⭐ Built for learning, clarity, and correctness</h2>
