class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            new_t = target - nums[i]

            if new_t in seen:
                return [seen[new_t], i]
            
            seen[nums[i]] = i

        return []