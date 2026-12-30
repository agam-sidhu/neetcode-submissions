class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        max_freq = 0
        res = 0
        l = 0
        for R in range(len(s)):
            count[s[R]] = count.get(s[R], 0) + 1
            max_freq = max(max_freq, count[s[R]])
            while (R-l +1) - max_freq > k:
                count[s[l]]-=1
                l+=1
            res = max(res, R-l+1)
        return res
        