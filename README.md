# 🧩 Part C — NLP Coding (spaCy)

**Name:** Yousef Aldandani  
**Student ID:** 700783505  
**Course:** Machine Learning / NLP Assignment 4  
**Date:** November 2025  

---

## 📘 Overview

This project solves two NLP tasks using the **spaCy** library.

### **Q1 

**Goal:**  
Clean and process a text to keep only **verbs** and **nouns** after lemmatization.

**Input Text:**

"John enjoys playing football while Mary loves reading books in the library."


**Expected Output:**


['enjoy', 'play', 'football', 'love', 'read', 'book', 'library']

---

### **Q2 — 

**Goal:**  
Identify named entities and warn if the text contains ambiguous pronouns (he/she/they).

**Input Text:**
"Chris met Alex at Apple headquarters in California. He told him about the new iPhone launch."

**Expected Output:**
Named Entities:
  Chris (PERSON)
  Alex (PERSON)
  Apple (ORG)
  California (GPE)
  iPhone (PRODUCT)

⚠️ Warning: Possible pronoun ambiguity detected!

---

## ⚙️ Requirements
Install dependencies before running:

```bash
pip install spacy
python -m spacy download en_core_web_sm


python partC_spacy_solution.py

---

## 🗂️ Files

| File Name | Description |
|------------|-------------|
| `partC_spacy_solution.py` | Main Python source code |
| `README.md` | Explanation, instructions, and student info |

---

✅ **All code is properly commented** and **student information is included** as required.
