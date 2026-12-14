from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        count_t = Counter(t)
        window = Counter()

        have = 0
        need = len(count_t)

        l = 0
        min_len = float("inf")
        start = 0

        for r in range(len(s)):
            c = s[r]
            window[c] += 1

            # One character type becomes satisfied
            if c in count_t and window[c] == count_t[c]:
                have += 1

            while have == need:

                # Update shortest window
                if r - l + 1 < min_len:
                    min_len = r - l + 1
                    start = l

                # Shrink window
                c = s[l]
                window[c] -= 1

                if c in count_t and window[c] < count_t[c]:
                    have -= 1

                l += 1

        if min_len == float("inf"):
            return ""

        return s[start:start + min_len]