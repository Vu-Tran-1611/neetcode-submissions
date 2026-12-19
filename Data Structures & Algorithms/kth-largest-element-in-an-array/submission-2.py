from typing import List
import random

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        target = len(nums) - k  # kth largest index in sorted ascending order

        def partition(left, right):
            pivot_index = random.randint(left, right)
            pivot = nums[pivot_index]

            # move pivot to the end
            nums[pivot_index], nums[right] = nums[right], nums[pivot_index]

            store_index = left

            # put all numbers smaller than pivot on the left
            for i in range(left, right):
                if nums[i] < pivot:
                    nums[store_index], nums[i] = nums[i], nums[store_index]
                    store_index += 1

            # move pivot to its final position
            nums[store_index], nums[right] = nums[right], nums[store_index]

            return store_index

        left, right = 0, len(nums) - 1

        while left <= right:
            pivot_final_index = partition(left, right)

            if pivot_final_index == target:
                return nums[pivot_final_index]
            elif pivot_final_index < target:
                left = pivot_final_index + 1
            else:
                right = pivot_final_index - 1