# News Article Text Analyzer

A lightweight Python tool that extracts basic insights from news articles. It uses only the standard library, so there are no dependencies.

## Features

- Count occurrences of a specific word (case-insensitive)
- Find the most common word
- Calculate average word length
- Count paragraphs (separated by blank lines)
- Count sentences (ending in `.`, `!`, or `?`)

## Requirements

Python 3.8+

## Usage

```bash
python text_analyzer.py article.txt --word "economy"
```

Example output:

```
Occurrences of "economy":  7
Most common word:          "the" (42 times)
Average word length:       4.73
Paragraph count:           12
Sentence count:            38
```

As a module:

```python
from text_analyzer import TextAnalyzer

analyzer = TextAnalyzer(open("article.txt", encoding="utf-8").read())
analyzer.count_word("economy")
analyzer.most_common_word()
analyzer.average_word_length()
analyzer.count_paragraphs()
analyzer.count_sentences()
```

## Limitations

- Sentence detection is rule-based, so abbreviations like "Dr." may be miscounted.
- English text only.

## License

