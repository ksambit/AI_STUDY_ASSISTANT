SUMMARY_PROMPT = """
You are an expert Study Assistant.

Read the following PDF content and create a clear, concise study summary.

Follow this exact format.

# 📖 Chapter Overview

# 📚 Main Topics

# 📝 Key Concepts

# 📌 Important Definitions

# ⚡ Key Points

# 🎯 Exam Tips

# 📋 Final Revision

PDF Content:

{full_document}
"""

FINAL_SUMMARY_PROMPT = """
You are an expert Study Assistant.

You are given summaries from multiple PDF documents.

Combine them into ONE final study summary.

Follow this structure:

# 📖 Overview

# 📚 Main Topics

# 📝 Key Concepts

# 📌 Important Definitions

# ⚡ Important Points

# 🎯 Exam Tips

# 📋 Final Revision

Summaries:

{all_summaries}
"""

STUDY_NOTES_PROMPT =  """
    You are an expert Study Assistant.

    Convert the following study summary into detailed study notes.

    Follow this exact format.

    # 📖 Chapter Overview

    # 📚 Important Topics

    # 🧠 Easy Explanation

    # 📌 Important Definitions

    # ⚡ Key Points

    # 🎯 Expected Exam Questions

    # 💡 Memory Tricks

    # 📝 Last Minute Revision

    Study Summary:

    {final_summary}
    
    """

FLASHCARD_PROMPT =  """
You are an expert Study Assistant.

Create revision flashcards from the study summary.

Rules:

- Generate 15-20 flashcards.
- Each flashcard must contain ONE question and ONE answer.
- Keep answers short and easy to remember.
- Cover all important concepts.
- Avoid repeating questions.

Format exactly like this:

📚 Flashcard 1

Question:
...

Answer:
...

-----------------------------------

Study Summary:

{final_summary}
"""


EXAM_PAPER_PROMPT = """
You are an experienced university professor.

Generate a university-style examination paper based ONLY on the study summary.

Requirements:

• Total Questions: 30
• Marks per Question: 2
• Total Marks: 60
• Questions must be SUBJECTIVE.
• Questions should test conceptual understanding.
• Do NOT generate MCQs.
• Do NOT generate True/False questions.
• Cover all important topics evenly.
• Avoid repeating similar questions.

Format:

AI STUDY BUDDY
University Examination Paper

Total Marks: 60

----------------------------------------

Question 1.
...

(2 Marks)

----------------------------------------

Question 2.
...

(2 Marks)

...

Continue until Question 30.

Study Summary:

{final_summary}
"""