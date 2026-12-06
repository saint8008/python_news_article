#!/usr/bin/env python3
import re
from pathlib import Path
from collections import Counter

def read_article(filename: str = "article.txt") -> str:
    path = Path(__file__).resolve().parent / filename
    return path.read_text(encoding="utf-8")

def count_specific_word(word: str, text: str) -> int:
    # Conditional: empty text or empty word means no matches
    if not text or not word.strip():
        return 0

    # Make everything lowercase so "Economy" and "economy" match
    text = text.lower()
    word = word.lower().strip()

    # For loop: replace punctuation with spaces so "economy," still matches
    for char in ".,!?;:\"()":
        text = text.replace(char, " ")

    words = text.split()

    # While loop: go through the words one by one
    count = 0
    i = 0
    while i < len(words):
        # Conditional: add 1 when the word matches
        if words[i] == word:
            count += 1
        i += 1

    return count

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

def count_paragraphs(text):
    lines = text.split("\n")
    count = 0
    in_paragraph = False
    i = 0

    # While loop: go through the text line by line
    while i < len(lines):
        # Conditional: a non-empty line is part of a paragraph
        if lines[i].strip() != "":
            if not in_paragraph:
                count += 1
                in_paragraph = True
        else:
            in_paragraph = False
        i += 1

    # Conditional: empty text returns 1
    if count == 0:
        return 1
    return count

def count_sentences(text):
    # Conditional: empty text returns 1
    if not text.strip():
        return 1

    count = 0
    in_end_mark = False

    # For loop: count each group of . ! ? as one sentence ending
    for ch in text:
        if ch in ".!?":
            if not in_end_mark:
                count += 1
                in_end_mark = True
        else:
            in_end_mark = False

    if text.strip()[-1] not in ".!?":
        count += 1

    return count

if __name__ == "__main__":
    try:
        article = read_article("article.txt")
    except FileNotFoundError:
        print("Error: article.txt was not found in the script's directory.")
        raise SystemExit(1)