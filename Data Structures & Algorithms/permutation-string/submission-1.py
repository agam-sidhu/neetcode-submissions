class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        if len(s1) == 0:
            return True
        s1Count = [0] * 26
        window = [0] * 26

        for c in s1:
            s1Count[ord(c) - ord('a')] += 1

        for i in range(len(s1)):
            window[ord(s2[i]) - ord('a')] += 1
        if window == s1Count:
            return True
        L = 0
        for R in range(len(s1), len(s2)):
            window[ord(s2[R]) - ord('a')] += 1
            window[ord(s2[L]) - ord('a')] -= 1
            L+=1
            if window == s1Count:
                return True
        return False