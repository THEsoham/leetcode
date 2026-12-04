class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        seen = {}

        for i in range(len(nums)):

            complement = target - nums[i]

            # 1. Check whether complement exists in seen
            if complement in seen:
            # 2. If it exists, return the two indices
                return [i, seen[complement] ]
            # 3. Otherwise, store nums[i] and its index\
            else:
                seen[nums[i]] = i




        

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna