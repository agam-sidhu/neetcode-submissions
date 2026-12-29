class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_count = {0: 1}
        current_sum = 0
        result = 0

        for n in nums:
            # Update running sum
            current_sum += n

            # Find the required previous prefix sum
            diff = current_sum - k

            # Count matching subarrays
            result += prefix_count.get(diff, 0)

            # Record the current prefix sum frequency
            prefix_count[current_sum] = prefix_count.get(current_sum, 0) + 1

        return result