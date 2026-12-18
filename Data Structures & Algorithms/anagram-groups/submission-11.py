class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = {}
        for s in strs:
            val = ''.join(sorted(s))
            if val in dictionary:
                dictionary[val].append(s)
            else:
                dictionary[val] =[s]
        return list(dictionary.values())