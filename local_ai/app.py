from langchain_ollama import ChatOllama
from vector import create_vector_db
from rectification import (
    evaluate_answer,
    verify_rectification,
    extract_follow_up
)
from prompts import QA_PROMPT
from main import (
    process_pdf,
    generate_pdf_summary,
    generate_final_summary,
    generate_study_notes,
    generate_flashcards,
    generate_exam_paper
)

from config import TOP_K, MODEL_NAME
import streamlit as st
import os


def handle_ollama_error(e):
    error = str(e).lower()

    if "model" in error:
        st.error(
            f"Model '{MODEL_NAME}' not found. Please install it in Ollama."
        )

    elif "connection" in error or "failed to connect" in error:
        st.error(
            "Unable to connect to Ollama. Please make sure Ollama is running."
        )

    else:
        st.error(f"Unexpected Error:\n{e}")

    st.stop()


st.title("AI Study Assistant")

if "final_summary" not in st.session_state:
    st.session_state.final_summary = None

if "rectification_result" not in st.session_state:
    st.session_state.rectification_result = None

if "follow_up_question" not in st.session_state:
    st.session_state.follow_up_question = None

if "follow_up_answer" not in st.session_state:
    st.session_state.follow_up_answer = ""

if "rectification_question" not in st.session_state:
    st.session_state.rectification_question = None

if "rectification_active" not in st.session_state:
    st.session_state.rectification_active = False

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "all_summaries" not in st.session_state:
    st.session_state.all_summaries = None

if "uploaded_files_name" not in st.session_state:
    st.session_state.uploaded_files_name = None

uploaded_files = st.file_uploader(
    "Upload one or more PDF files",
    type="pdf",
    accept_multiple_files=True
)

question = st.text_input(
    "Ask a question about your PDF"
)

student_answer = st.text_area(
    "Your answer",
    placeholder="Write what you think the answer is..."
)

check_answer_button = st.button(
    "🧠 Check My Answer"
)

summary_button = st.button(
    "📝 Generate PDF Summary"
)

study_notes_button = st.button(
    "📖 Generate Study Notes"
)

flashcard_button = st.button(
    "📚 Generate Flashcards"
)

exam_button = st.button(
    "🎓 Generate University Exam Paper"
)


if not uploaded_files and (
    summary_button
    or study_notes_button
    or flashcard_button
    or exam_button
    or question
    or check_answer_button
):
    st.warning("Please upload at least one PDF first.")
    st.stop()

if uploaded_files:

    current_files = [
        file.name for file in uploaded_files
    ]

    if current_files != st.session_state.uploaded_files_name:

        with st.spinner("Processing uploaded PDF(s)..."):

            st.session_state.uploaded_files_name = current_files

            st.session_state.final_summary = None
            st.session_state.vector_db = None
            st.session_state.all_summaries = None

            all_documents = []
            all_chunks = []
            all_summaries = []

            os.makedirs("uploads", exist_ok=True)

            for uploaded_file in uploaded_files:

                file_path = os.path.join(
                    "uploads",
                    uploaded_file.name
                )

                with open(file_path, "wb") as f:
                    f.write(
                        uploaded_file.getbuffer()
                    )

                try:

                    documents, chunks = process_pdf(
                        file_path
                    )

                except ValueError as e:

                    st.error(str(e))
                    st.stop()

                all_documents.extend(documents)
                all_chunks.extend(chunks)

                full_document = "\n\n".join(
                    doc.page_content
                    for doc in documents
                )

                try:

                    summary = generate_pdf_summary(
                        full_document
                    )

                    all_summaries.append(summary)

                except Exception as e:
                    handle_ollama_error(e)

            try:

                st.session_state.vector_db = create_vector_db(
                    all_chunks
                )

            except Exception as e:
                handle_ollama_error(e)

            st.session_state.all_summaries = all_summaries

            st.success(
                f"✅ Successfully processed "
                f"{len(uploaded_files)} PDF(s)."
            )

    else:

        st.success(
            f"✅ {len(uploaded_files)} PDF(s) already processed."
        )

    if st.session_state.vector_db is None:
        st.stop()

    retriever = st.session_state.vector_db.as_retriever(
        search_kwargs={
            "k": TOP_K
        }
    )

    try:

        llm = ChatOllama(
            model=MODEL_NAME
        )

    except Exception as e:
        handle_ollama_error(e)

    check_follow_up_button = False
    exit_rectification_button = False
    follow_up_answer = ""

    if check_answer_button:

        if not question:
            st.warning(
                "Please enter a question first."
            )
            st.stop()

        if not student_answer:
            st.warning(
                "Please enter your answer first."
            )
            st.stop()

        try:

            docs = retriever.invoke(
                question
            )

            context = ""

            for doc in docs:
                context += (
                    doc.page_content
                    + "\n\n"
                )

            result = evaluate_answer(
                question,
                context,
                student_answer
            )

            st.session_state.rectification_result = result

            st.session_state.rectification_active = True

            st.session_state.rectification_question = question

            st.session_state.follow_up_question = (
                extract_follow_up(result)
            )

            st.subheader(
                "🧠 Answer Analysis"
            )

            st.write(
                st.session_state.rectification_result
            )

        except Exception as e:
            handle_ollama_error(e)


    if (
        st.session_state.rectification_active
        and st.session_state.follow_up_question
    ):

        st.subheader(
            "❓ Follow-up Question"
        )

        st.write(
            st.session_state.follow_up_question
        )

        follow_up_answer = st.text_area(
            "Your follow-up answer",
            key="follow_up_answer"
        )

        check_follow_up_button = st.button(
            "🧠 Check Understanding"
        )

        exit_rectification_button = st.button(
            "🛑 Exit Rectification"
        )


    if exit_rectification_button:

        st.session_state.rectification_active = False

        st.session_state.follow_up_question = None

        st.session_state.follow_up_answer = ""

        st.success(
            "✅ Rectification session ended."
        )

        st.rerun()


    if check_follow_up_button:

        if not follow_up_answer:

            st.warning(
                "Please enter your follow-up answer first."
            )

            st.stop()

        try:

            docs = retriever.invoke(
                st.session_state.rectification_question
            )

            context = ""

            for doc in docs:
                context += (
                    doc.page_content
                    + "\n\n"
                )

            verification = verify_rectification(
                st.session_state.rectification_question,
                context,
                follow_up_answer
            )

            st.subheader(
                "🧠 Understanding Check"
            )

            st.write(
                verification
            )

        except Exception as e:
            handle_ollama_error(e)


    if summary_button:

        try:

            if st.session_state.final_summary is None:

                st.session_state.final_summary = (
                    generate_final_summary(
                        "\n\n".join(
                            st.session_state.all_summaries
                        )
                    )
                )

            st.subheader(
                "📝 PDF Summary"
            )

            st.write(
                st.session_state.final_summary
            )

            st.download_button(
                "📥 Download Summary",
                st.session_state.final_summary,
                file_name="PDF_Summary.txt"
            )

        except Exception as e:
            handle_ollama_error(e)



    if study_notes_button:

        try:

            if st.session_state.final_summary is None:

                st.session_state.final_summary = (
                    generate_final_summary(
                        "\n\n".join(
                            st.session_state.all_summaries
                        )
                    )
                )

            study_notes = generate_study_notes(
                st.session_state.final_summary
            )

            st.subheader(
                "📖 Study Notes"
            )

            st.write(
                study_notes
            )

            st.download_button(
                "📥 Download Study Notes",
                study_notes,
                file_name="Study_Notes.txt"
            )

        except Exception as e:
            handle_ollama_error(e)

    if flashcard_button:

        try:

            if st.session_state.final_summary is None:

                st.session_state.final_summary = (
                    generate_final_summary(
                        "\n\n".join(
                            st.session_state.all_summaries
                        )
                    )
                )

            flashcards = generate_flashcards(
                st.session_state.final_summary
            )

            st.subheader(
                "📚 Flashcards"
            )

            st.write(
                flashcards
            )

            st.download_button(
                "📥 Download Flashcards",
                flashcards,
                file_name="Flashcards.txt"
            )

        except Exception as e:
            handle_ollama_error(e)


    if exam_button:

        try:

            if st.session_state.final_summary is None:

                st.session_state.final_summary = (
                    generate_final_summary(
                        "\n\n".join(
                            st.session_state.all_summaries
                        )
                    )
                )

            exam_paper = generate_exam_paper(
                st.session_state.final_summary
            )

            st.subheader(
                "🎓 University Exam Paper"
            )

            st.write(
                exam_paper
            )

            st.download_button(
                "📥 Download Exam Paper",
                exam_paper,
                file_name="University_Exam_Paper.txt"
            )

        except Exception as e:
            handle_ollama_error(e)

    if question:

        try:

            context = ""

            docs = retriever.invoke(
                question
            )

            for doc in docs:
                context += (
                    doc.page_content
                    + "\n\n"
                )

            prompt = QA_PROMPT.format(
                context=context,
                question=question
            )

            response = llm.invoke(
                prompt
            )

            st.subheader(
                "🤖 AI Answer"
            )

            st.write(
                response.content
            )

            st.divider()

            st.subheader(
                "📄 Sources"
            )

            unique_sources = set()

            for doc in docs:

                source = os.path.basename(
                    doc.metadata["source"]
                )

                page = (
                    doc.metadata["page"]
                    + 1
                )

                unique_sources.add(
                    (source, page)
                )

            for source, page in sorted(
                unique_sources
            ):

                st.write(
                    f"📄 {source} — Page {page}"
                )

        except Exception as e:
            handle_ollama_error(e)