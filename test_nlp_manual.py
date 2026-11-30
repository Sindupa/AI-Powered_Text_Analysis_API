from app.nlp import (
    analyze_sentiment,
    extract_keywords,
    summarize_text
)

text = """
Artificial intelligence is changing the world.
It helps businesses automate tasks and improve productivity.
Machine learning is an important part of artificial intelligence.
Many companies use AI to improve their services.
"""

print("Sentiment:", analyze_sentiment(text))

print("Keywords:", extract_keywords(text))

print("Summary:", summarize_text(text))