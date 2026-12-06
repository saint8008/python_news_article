#!/usr/bin/env python3
import re
from pathlib import Path
from collections import Counter

def read_article(filename: str = "article.txt") -> str:
    path = Path(__file__).resolve().parent / filename
    return path.read_text(encoding="utf-8")

def count_specific_word(text: str, target_word: str) -> int:
    word = word.strip()
    if not text or not word:
        return 0
    pattern = rf"(?<!\w){re.escape(word)}(?!\w)"
    return len(re.findall(pattern, text, flags=re.IGNORECASE))

def identify_most_common_word(text: str):
    """Return the most common word in `text` (case-insensitive), or None if there are no words."""
    if not text:
        return None
    words = re.findall(r"\w+(?:'\w+)?", text.lower())
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]

def calculate_average_word_length(text: str) -> float:
    """Return the average word length in `text`, ignoring punctuation. Empty text returns 0."""
    if not text:
        return 0.0
    words = re.findall(r"\w+(?:'\w+)?", text)
    if not words:
        return 0.0
    total_letters = sum(len(w.replace("'", "")) for w in words)
    return total_letters / len(words)

def count_paragraphs(text: str) -> int:
    """Return the number of paragraphs in `text`, separated by empty lines. Empty text returns 1."""
    text = text.strip()
    if not text:
        return 1
    return len(re.split(r"\n\s*\n", text))

def count_sentences(text: str) -> int:
    """Return the number of sentences in `text`, based on . ! ? punctuation. Empty text returns 1."""
    text = text.strip()
    if not text:
        return 1
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return len(sentences)

if __name__ == "__main__":
    try:
        article = read_article("article.txt")
    except FileNotFoundError:
        print("Error: article.txt was not found in the script's directory.")
        raise SystemExit(1)