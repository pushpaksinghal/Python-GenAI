# Problem 6: CSV Text Cleaner
# Clean text fields by removing unwanted symbols and normalizing spaces.

import re

def clean_csv(text):
    parts = text.split(",")
    cleaned = []
    for part in parts:
        clean = re.sub(r"[!@#$%^&*]", "", part).strip()
        if clean:
            cleaned.append(clean)
    return ", ".join(cleaned)

print(clean_csv("John,, Doe!!, New York "))  # Expected: John, Doe, New York
