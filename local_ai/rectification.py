from langchain_ollama import ChatOllama
from prompts import (
    RECTIFICATION_PROMPT,
    VERIFY_RECTIFICATION_PROMPT
)
from config import MODEL_NAME


llm = ChatOllama(
    model=MODEL_NAME
)


def evaluate_answer(question, context, student_answer):

    prompt = RECTIFICATION_PROMPT.format(
        context=context,
        question=question,
        student_answer=student_answer
    )

    response = llm.invoke(prompt)

    return response.content


def verify_rectification(question, context, student_answer):

    prompt = VERIFY_RECTIFICATION_PROMPT.format(
        context=context,
        question=question,
        student_answer=student_answer
    )

    response = llm.invoke(prompt)

    return response.content

def extract_follow_up(result):

    if "FOLLOW_UP:" not in result:
        return None

    follow_up = result.split("FOLLOW_UP:", 1)[1].strip()

    return follow_up