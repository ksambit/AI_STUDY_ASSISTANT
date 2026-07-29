from prompts import (
    SUMMARY_PROMPT,
    FINAL_SUMMARY_PROMPT,
    STUDY_NOTES_PROMPT,
    FLASHCARD_PROMPT,
    EXAM_PAPER_PROMPT,
)
from langchain_ollama import ChatOllama
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import (
    MODEL_NAME,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)
import streamlit as st

@st.cache_data
def process_pdf(file_path):

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    if not documents:
        raise ValueError("The uploaded PDF is empty or could not be read.")

   
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = text_splitter.split_documents(documents)
    if not chunks:
         raise ValueError("No readable text found in the uploaded PDF.")

    return documents,chunks

@st.cache_data
def generate_pdf_summary(full_document):

    llm = ChatOllama(
    model=MODEL_NAME
)

    prompt = SUMMARY_PROMPT.format(
    full_document=full_document
   )

    response = llm.invoke(prompt)

    return response.content



def generate_final_summary(all_summaries):

    llm = ChatOllama(
        model=MODEL_NAME
    )

    prompt = FINAL_SUMMARY_PROMPT.format(
        all_summaries=all_summaries
    )

    response = llm.invoke(prompt)

    return response.content

def generate_study_notes(final_summary):

    llm = ChatOllama(
        model=MODEL_NAME
    )

    prompt = STUDY_NOTES_PROMPT.format(
        final_summary=final_summary
    )
    response = llm.invoke(prompt)

    return response.content

def generate_flashcards(final_summary):

    llm = ChatOllama(
        model=MODEL_NAME
    )

    prompt = FLASHCARD_PROMPT.format(
       final_summary=final_summary
    )
    response = llm.invoke(prompt)

    return response.content

def generate_exam_paper(final_summary):

    llm = ChatOllama(
        model=MODEL_NAME
    )

    prompt = EXAM_PAPER_PROMPT.format(
       final_summary=final_summary
    )

    response = llm.invoke(prompt)

    return response.content