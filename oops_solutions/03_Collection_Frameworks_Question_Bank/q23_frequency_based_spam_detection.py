# Problem 23: Frequency-Based Spam Detection
# Flag users with repeated messages above threshold.

from collections import Counter

def detect_spam(user_messages, threshold=2):
    spammers = []
    for user, messages in user_messages.items():
        counts = Counter(messages)
        if max(counts.values()) >= threshold:
            spammers.append(user)
    return spammers

data = {"alex": ["hi", "hi", "hi"], "neha": ["ok", "thanks"]}
print(detect_spam(data))  # Expected: ['alex']
