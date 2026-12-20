class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return nums != set(nums)