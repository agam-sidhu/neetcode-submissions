class Solution:
    def sortColors(self, nums: List[int]) -> None:
        l = 0
        mid = 0
        r = len(nums) - 1

        # Loop while unprocessed elements remain
        while mid<= r:
            # Case 1: Encounter a 0
            if nums[mid] == 0:
               nums[mid], nums[l] = nums[l], nums[mid] 
               l+=1
               mid+=1
            # Case 2: Encounter a 1
            elif nums[mid] == 1:
              mid+=1
            # Case 3: Encounter a 2
            else:
               nums[r], nums[mid] = nums[mid], nums[r]
               r-=1
        