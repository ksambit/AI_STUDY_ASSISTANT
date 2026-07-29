from config import EMBEDDING_MODEL,DB_FOLDER
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
import streamlit as st


@st.cache_resource
def create_vector_db(chunks):

    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )

    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_FOLDER
    )


    return vector_db

def load_vector_db():
    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )

    vector_db = Chroma(
        persist_directory=DB_FOLDER,
        embedding_function=embeddings
    )

    return vector_db