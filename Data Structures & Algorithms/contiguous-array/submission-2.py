class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first_seen = {0:-1}
        current_sum = 0
        max_len = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                current_sum -= 1
            else:
                current_sum+=1
            if current_sum in first_seen:
                max_len = max(max_len, i - first_seen[current_sum])
            else:
                first_seen[current_sum] = i
        return max_len    
        
