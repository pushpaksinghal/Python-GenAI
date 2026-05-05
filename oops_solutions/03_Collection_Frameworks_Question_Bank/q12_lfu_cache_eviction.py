# Problem 12: Frequency-Based Cache Eviction (LFU)
# Evict least frequently used item when cache is full.

from collections import Counter

class LFUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.freq = Counter()

    def access(self, key):
        if key not in self.cache:
            if len(self.cache) >= self.capacity:
                evict_key = min(self.freq, key=self.freq.get)
                print(f"Evicted: {evict_key}")
                del self.cache[evict_key]
                del self.freq[evict_key]
            self.cache[key] = True
        self.freq[key] += 1

lfu = LFUCache(3)
for item in ["A", "B", "A", "C", "D"]:
    lfu.access(item)
