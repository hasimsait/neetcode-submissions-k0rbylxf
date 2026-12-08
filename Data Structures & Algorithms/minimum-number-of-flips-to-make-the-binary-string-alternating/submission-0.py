class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        # Mismatches against "0101..."
        diff0 = sum(int(c) != (i & 1) for i, c in enumerate(s))
        ans = min(diff0, n - diff0)

        if n % 2 == 0:
            return ans

        for c in s:
            m = 1 if c == '1' else 0
            diff0 = n - 1 - diff0 + 2 * m
            ans = min(ans, diff0, n - diff0)

        return ans