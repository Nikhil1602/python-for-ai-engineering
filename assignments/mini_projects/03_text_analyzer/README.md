# Project 3: Text Analyzer 🟡

## The task
Read any `.txt` file and print a report about it. Use the included `sample_text.txt` to start.

## Requirements
Write a function `analyze(text)` that returns a dictionary with:
- number of characters, words, sentences and paragraphs
- average word length
- the 10 most common words, **ignoring** common "stop words" (the, a, is, and, ...)
- the longest word
- an estimated reading time (≈ 200 words per minute)

Then:
- Print the report nicely.
- Save the report to `report.json`.
- Let the user pass the file path, or use `sample_text.txt` by default.

## Bonus ⭐
- Count how many words are positive/negative using two small word lists (a tiny "sentiment analyzer").

## Concepts practised
strings & string methods · dictionaries · `collections.Counter` · functions · file reading · JSON

## AI connection
Tokenising, removing stop words and counting words are classic **NLP preprocessing** steps.
