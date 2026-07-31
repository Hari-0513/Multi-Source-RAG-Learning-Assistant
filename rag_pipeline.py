import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import FastEmbedEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_core.documents import Document

load_dotenv()

def process_pdf(pdf_file_path):
    loader = PyPDFLoader(pdf_file_path)
    return loader.load()

def process_youtube(youtube_url):
    # Extract video ID from URL
    if "v=" in youtube_url:
        video_id = youtube_url.split("v=")[1].split("&")[0]
    elif "youtu.be/" in youtube_url:
        video_id = youtube_url.split("youtu.be/")[1].split("?")[0]
    else:
        video_id = youtube_url

    # Fetch transcript
    transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
    text = " ".join([item['text'] for item in transcript_list])

    # Return as a LangChain Document
    return [Document(page_content=text, metadata={"source": youtube_url})]

def build_vector_store(docs):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(docs)
    
    # FastEmbed runs locally without PyTorch or API key issues
    embeddings = FastEmbedEmbeddings()
    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore

def answer_query(vectorstore, query):
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.3)
    
    prompt = ChatPromptTemplate.from_template("""
    Answer the question based only on the provided context:
    
    <context>
    {context}
    </context>
    
    Question: {input}
    """)
    
    combine_docs_chain = create_stuff_documents_chain(llm, prompt)
    retrieval_chain = create_retrieval_chain(vectorstore.as_retriever(), combine_docs_chain)
    
    response = retrieval_chain.invoke({"input": query})
    return response["answer"]