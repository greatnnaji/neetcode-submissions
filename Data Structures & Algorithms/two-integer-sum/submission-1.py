class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idxmap = {}
        for i, num in enumerate(nums):
            val = target - num

            if val in idxmap:
                return [idxmap[val], i]

            idxmap[num] = i

        return []
