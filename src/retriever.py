
import json
import re
import math
from collections import Counter


def tokenize(text):
    return re.findall(r"\b[a-z0-9]+\b", text.lower())


def load_documents(path):
    with open(path, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def calculate_idf(documents):
    total_documents = len(documents)
    document_frequency = Counter()

    for document in documents:
        words = set(tokenize(document["title"] + " " + document["content"]))
        for word in words:
            document_frequency[word] += 1

    idf = {}

    for word, frequency in document_frequency.items():
        idf[word] = math.log(
            (1 + total_documents) / (1 + frequency)
        ) + 1

    return idf


def create_vector(text, idf):
    words = tokenize(text)
    counts = Counter(words)
    total_words = max(len(words), 1)

    vector = {}

    for word, count in counts.items():
        if word in idf:
            vector[word] = (count / total_words) * idf[word]

    return vector


def cosine_similarity(vector_a, vector_b):
    common_words = set(vector_a) & set(vector_b)

    dot_product = sum(
        vector_a[word] * vector_b[word]
        for word in common_words
    )

    magnitude_a = math.sqrt(sum(value ** 2 for value in vector_a.values()))
    magnitude_b = math.sqrt(sum(value ** 2 for value in vector_b.values()))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def retrieve(question, documents, idf):
    question_vector = create_vector(question, idf)

    best_document = None
    best_score = 0.0

    for document in documents:
        document_text = document["title"] + " " + document["content"]
        document_vector = create_vector(document_text, idf)

        score = cosine_similarity(question_vector, document_vector)

        if score > best_score:
            best_score = score
            best_document = document

    return best_document, best_score
