# 📘 GenAI-Powered Multi-Source Learning Assistant

## 🔍 Problem Statement

Students and researchers often struggle to extract useful information from lengthy documents and video lectures. Reading entire PDFs or watching long videos is time-consuming and inefficient.

There is a need for an intelligent system that can understand multiple media sources and provide quick, accurate answers to user queries.

---

## 💡 Solution

This project presents a **Generative AI-based Learning Assistant** that can analyze and understand content from:

* 📄 PDF documents
* 📺 YouTube lecture videos

The system uses **Retrieval-Augmented Generation (RAG)** to provide context-aware answers based on the uploaded content.

---

## 🚀 Features

* 📄 Upload and analyze PDF documents
* 📺 Extract and process YouTube video transcripts
* ❓ Ask questions from both PDFs and videos
* 🧠 Context-aware AI responses using LLM
* 📌 Supports multiple documents and sources
* ⚡ Fast semantic search using vector database

---

## 🧠 System Architecture

The system follows a **Retrieval-Augmented Generation (RAG)** architecture:

1. User uploads PDF or provides YouTube link
2. Text is extracted and processed
3. Content is split into smaller chunks
4. Chunks are converted into embeddings
5. Embeddings are stored in a vector database
6. User query is matched with relevant chunks
7. LLM generates response based on retrieved context

---

## 🛠 Tech Stack

| Component        | Technology                  |
| ---------------- | --------------------------- |
| Language         | Python                      |
| Frontend         | Streamlit                   |
| Backend          | Python                      |
| AI Framework     | LangChain                   |
| LLM              | OpenAI GPT / Gemini / Llama |
| Vector Database  | ChromaDB / FAISS            |
| PDF Processing   | PyPDF                       |
| Video Processing | YouTube Transcript API      |

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/ai-media-learning-assistant.git
cd ai-media-learning-assistant
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the application:

```bash
streamlit run app.py
```

Then:

1. Upload a PDF file
2. Paste a YouTube video link
3. Ask questions related to the content

---

## 📂 Project Structure

```bash
ai-media-learning-assistant/
│
├── app.py
├── pdf_loader.py
├── youtube_loader.py
├── rag_pipeline.py
├── requirements.txt
└── README.md
```

---

## 📊 Applications

* 🎓 Student learning assistant
* 📚 Research paper analysis
* 🧑‍🏫 Lecture understanding tool
* 📝 Exam preparation assistant

---

## ⭐ Future Enhancements

* 🔹 Chat history support
* 🔹 Multi-language support
* 🔹 Voice input integration
* 🔹 Advanced summarization
* 🔹 Quiz and MCQ generation


---

## 📌 Conclusion

This project demonstrates how Generative AI can be used to build intelligent systems that understand and analyze multiple media sources. By combining LLMs with vector databases and retrieval techniques, the system provides accurate and context-aware responses, improving learning efficiency. 

---
