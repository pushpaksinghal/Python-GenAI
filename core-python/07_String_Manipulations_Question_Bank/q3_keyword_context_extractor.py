# Problem 3: Keyword Context Extractor
# Extract 5 words before and after each keyword occurrence.

def extract_context(paragraph, keyword, window=5):
    words = paragraph.split()
    results = []
    for i, word in enumerate(words):
        if word.lower() == keyword.lower():
            start = max(0, i - window)
            end = min(len(words), i + window + 1)
            context = " ".join(words[start:end])
            results.append(f"Context: \"{context}\"")
    return results

paragraph = "Python is powerful and widely used in data engineering and automation."
for ctx in extract_context(paragraph, "data"):
    print(ctx)
