"""
Project: Smart Plagiarism Checker

Description:
A Python application that compares two text inputs and calculates 
their similarity percentage using set operations. It filters out 
common stopwords and provides a detailed similarity report.

Features:
- Input two text passages
- Remove stopwords for better accuracy
- Clean punctuation and normalize text
- Calculate similarity percentage
- Display matched and unique words
- Provide plagiarism verdict
"""

def preprocess(text):
    stopwords = {"the", "is", "and", "are", "a", "an", "in", "on", "of", "to"}
    words = text.lower().split()
    clean = []

    for w in words:
        w = w.strip(".,!?;:")
        if w and w not in stopwords:
            clean.append(w)

    return set(clean)


def calculate_similarity(set1, set2):
    common = set1 & set2
    total = set1 | set2

    if len(total) == 0:
        return 0, common, set(), set()

    similarity = (len(common) / len(total)) * 100
    only1 = set1 - set2
    only2 = set2 - set1

    return round(similarity, 2), common, only1, only2


def verdict(score):
    if score >= 75:
        return "High Similarity (Possible Plagiarism)"
    elif score >= 40:
        return "Moderate Similarity"
    else:
        return "Low Similarity"


text1 = input("Enter Text 1: ")
text2 = input("Enter Text 2: ")

set1 = preprocess(text1)
set2 = preprocess(text2)

score, common, only1, only2 = calculate_similarity(set1, set2)

print("\n----- Similarity Report -----")
print("Similarity:", score, "%")
print("Matched Words:", ", ".join(common) if common else "None")
print("Unique in Text1:", ", ".join(only1) if only1 else "None")
print("Unique in Text2:", ", ".join(only2) if only2 else "None")
print("Verdict:", verdict(score))
print("-----------------------------")