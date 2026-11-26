class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_idx = {}
        for i, n in enumerate(nums):
            tgt = target - n
            if tgt in num_idx:
                return [num_idx[tgt], i]
            num_idx[n] = i
        return [-1, -1]
        

        