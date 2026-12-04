"""
Project 5: AI Chatbot Using Python
Uses Bag-of-Words + Cosine Similarity (pure Python + math, zero external API keys needed)
to match user questions against a customizable knowledge base.
"""

import math
import re
from collections import Counter

KNOWLEDGE_BASE = [
    ("hello hi hey greetings good morning", "Hello! I am your Python AI Assistant. Ask me anything about Python, SQL, Machine Learning, or Power BI!"),
    ("what is python programming language", "Python is a high-level, interpreted programming language widely used for Data Science, Machine Learning, Web Development, and Automation."),
    ("what is machine learning ml", "Machine Learning is a branch of AI where algorithms learn patterns from historical data to make predictions or decisions without being explicitly programmed."),
    ("what is linear regression", "Linear Regression is a supervised ML algorithm that predicts a continuous numeric value (like laptop or house price) by fitting a linear relationship between features and target."),
    ("what is sql database joins", "SQL (Structured Query Language) is used to manage relational databases. Joins (INNER, LEFT, RIGHT, FULL) combine rows from multiple tables based on a related column."),
    ("what is power bi dax", "Power BI is a Business Intelligence tool by Microsoft. DAX (Data Analysis Expressions) is its formula language for creating calculated columns and dynamic measures."),
    ("what is streamlit", "Streamlit is an open-source Python framework for quickly building interactive data science and machine learning web apps."),
    ("what is pandas numpy", "NumPy provides fast numerical arrays and math operations, while Pandas provides DataFrames for cleaning, filtering, grouping, and analyzing tabular datasets."),
    ("help commands what can you do", "You can ask me about Python, Machine Learning, Linear Regression, SQL, Power BI/DAX, Pandas/NumPy, or Streamlit. Type 'exit' to quit."),
    ("bye goodbye quit exit", "Goodbye! Best of luck with your Data Science projects!"),
]


def tokenize(text: str) -> list:
    return re.findall(r"[a-z0-9]+", text.lower())


def cosine_similarity(tokens_a: list, tokens_b: list) -> float:
    c1, c2 = Counter(tokens_a), Counter(tokens_b)
    common = set(c1.keys()) & set(c2.keys())
    dot = sum(c1[w] * c2[w] for w in common)
    mag1 = math.sqrt(sum(v * v for v in c1.values()))
    mag2 = math.sqrt(sum(v * v for v in c2.values()))
    if mag1 == 0 or mag2 == 0:
        return 0.0
    return dot / (mag1 * mag2)


def get_response(user_input: str) -> str:
    user_tokens = tokenize(user_input)
    if not user_tokens:
        return "Please type a question so I can help!"

    best_score = 0.0
    best_answer = "I'm not sure about that yet. Try asking about Python, SQL, Machine Learning, Power BI, Pandas, or Streamlit!"
    for pattern, answer in KNOWLEDGE_BASE:
        score = cosine_similarity(user_tokens, tokenize(pattern))
        if score > best_score:
            best_score = score
            best_answer = answer

    return best_answer if best_score >= 0.15 else "I'm still learning! Try asking about Python, Machine Learning, SQL, Power BI, or Streamlit."


if __name__ == "__main__":
    print("=== Python AI Chatbot (type 'exit' to stop) ===")
    while True:
        user_msg = input("You: ").strip()
        if user_msg.lower() in ("exit", "quit", "bye"):
            print("Bot:", get_response("bye"))
            break
        print("Bot:", get_response(user_msg))
