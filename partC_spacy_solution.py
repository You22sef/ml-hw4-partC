"""
Homework 4 — Part C (spaCy)
Name: Yousef Aldandani
Student ID: 700783505
Date: November 2025

Description:
This script contains solutions for:
Q1 — Tokenization, stopword removal, lemmatization, and POS filtering.
Q2 — Named Entity Recognition (NER) and pronoun ambiguity detection.
"""

import spacy
from spacy.lang.en.stop_words import STOP_WORDS


# ============ Q1 ============
def process_text_q1(text):
    """Return lemmas of verbs and nouns only, with stopwords removed."""
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)

    filtered = [
        token.lemma_
        for token in doc
        if token.pos_ in {"VERB", "NOUN"} and token.text.lower() not in STOP_WORDS
    ]
    return filtered


# ============ Q2 ============
def analyze_text_q2(text):
    """Print named entities and warn if pronouns like he/she/they appear."""
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)

    print("Named Entities:")
    for ent in doc.ents:
        print(f"  {ent.text} ({ent.label_})")

    pronouns = {"he", "she", "they"}
    if any(tok.text.lower() in pronouns for tok in doc):
        print("\n⚠️ Warning: Possible pronoun ambiguity detected!")


# ============ MAIN ============
if __name__ == "__main__":
    text_q1 = "John enjoys playing football while Mary loves reading books in the library."
    print("Q1 — Filtered Tokens:")
    print(process_text_q1(text_q1))
    print("-" * 50)

    text_q2 = "Chris met Alex at Apple headquarters in California. He told him about the new iPhone launch."
    print("Q2 — Named Entity Recognition:")
    analyze_text_q2(text_q2)
