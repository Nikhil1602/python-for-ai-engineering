"""
Project 3: Text Analyzer - solution
Run:  python main.py                       (analyzes ../sample_text.txt)
      python main.py path/to/your_file.txt
"""

import json
import string
import sys
from collections import Counter
from pathlib import Path

STOP_WORDS = {
    "the", "a", "an", "is", "are", "and", "or", "to", "of", "in", "it", "for", "with",
    "we", "you", "they", "that", "this", "on", "as", "be", "but", "at", "by", "from",
    "has", "have", "can", "after", "not", "way", "their", "makes", "every", "keep",
}
POSITIVE = {"amazing", "great", "good", "simple", "popular", "enjoy", "better", "curious"}
NEGATIVE = {"afraid", "mistakes", "errors", "bad", "hard", "difficult"}


def tokenize(text):
    """Lowercase, remove punctuation, split into words."""
    cleaned = text.lower().translate(str.maketrans("", "", string.punctuation))
    return cleaned.split()


def analyze(text):
    words = tokenize(text)
    meaningful = [w for w in words if w not in STOP_WORDS]
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    paragraphs = [p for p in text.split("\n\n") if p.strip()]

    return {
        "characters": len(text),
        "words": len(words),
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "average_word_length": round(sum(len(w) for w in words) / len(words), 2),
        "top_words": Counter(meaningful).most_common(10),
        "longest_word": max(words, key=len),
        "reading_time_minutes": round(len(words) / 200, 1),
        "positive_words": sum(1 for w in words if w in POSITIVE),
        "negative_words": sum(1 for w in words if w in NEGATIVE),
    }


def print_report(report):
    print("=" * 40)
    print("TEXT ANALYSIS REPORT")
    print("=" * 40)
    for key, value in report.items():
        if key == "top_words":
            print("Top words:")
            for word, count in value:
                print(f"   {word:<15}{count}")
        else:
            print(f"{key.replace('_', ' ').capitalize():<25}{value}")
    mood = "positive 😊" if report["positive_words"] > report["negative_words"] else "neutral/negative"
    print(f"Overall mood: {mood}")


def main():
    default_file = Path(__file__).parent.parent / "sample_text.txt"
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_file
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"File not found: {path}")
        return

    report = analyze(text)
    print_report(report)

    out = Path(__file__).parent / "report.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nReport saved to {out.name}")


if __name__ == "__main__":
    main()
