class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n - 1
        while l <= r:
            half = l + ((r - l) // 2)
            if nums[half] == target:
                return half
            elif target < nums[half]:
                r = half - 1
            else:
                l = half + 1 
        return -1



        