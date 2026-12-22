from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        frequencies = sorted(freq.values())
        deletions = 0
        while len(frequencies) > k:
            deletions += frequencies.pop(0)
        return deletions