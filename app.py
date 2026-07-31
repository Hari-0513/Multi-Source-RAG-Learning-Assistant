import streamlit as st
from rag_pipeline import load_pdf, load_youtube, split_text, create_vector_store
from langchain_community.llms import Ollama

st.title("📚 Free RAG (PDF + YouTube)")

option = st.radio("Choose input type:", ["PDF", "YouTube"])

documents = []

# -------- PDF --------
if option == "PDF":
    uploaded_file = st.file_uploader("Upload PDF", type="pdf")

    if uploaded_file:
        with open("temp.pdf", "wb") as f:
            f.write(uploaded_file.read())

        documents = load_pdf("temp.pdf")


# -------- YOUTUBE --------
elif option == "YouTube":
    video_url = st.text_input("Enter YouTube URL")

    if video_url:
        documents = load_youtube(video_url)


# -------- PROCESS --------
if documents:
    st.success("Data loaded!")

    chunks = split_text(documents)
    vectorstore = create_vector_store(chunks)

    query = st.text_input("Ask question:")

    if query:
        docs = vectorstore.similarity_search(query)

        context = "\n".join([doc.page_content for doc in docs])

        llm = Ollama(model="llama3")

        prompt = f"""
        Answer only using this context:

        {context}

        Question: {query}
        """

        response = llm.invoke(prompt)

        st.write("### 🤖 Answer:")
        st.write(response)