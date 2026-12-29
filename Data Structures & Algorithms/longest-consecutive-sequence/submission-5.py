class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = set(nums)
        longest_len = 0
        for n in res:
            if n-1 not in res:
                length = 1
                while n + length in res:
                    length+=1
                longest_len = max(longest_len, length)
        return longest_len
        