#!/usr/bin/env python3
import re
from pathlib import Path

def read_article(filename: str = "article.txt") -> str:
    path = Path(__file__).resolve().parent / filename
    return path.read_text(encoding="utf-8")

def count_specific_word(text: str, target_word: str) -> int:
    word = word.strip()
    if not text or not word:
        return 0
    pattern = rf"(?<!\w){re.escape(word)}(?!\w)"
    return len(re.findall(pattern, text, flags=re.IGNORECASE))

def identify_most_common_word(str):
    pass

def calculate_average_word_length(str):
    pass

def count_paragraphs(str):
    pass

def count_sentences(str):
    pass

if __name__ == "__main__":
    try:
        article = read_article("article.txt")
    except FileNotFoundError:
        print("Error: article.txt was not found in the script's directory.")
        raise SystemExit(1)