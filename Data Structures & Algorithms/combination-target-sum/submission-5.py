class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(start, curr, lst):
            if curr == target:
                res.append(lst.copy())
                return
            if curr > target:
                return
            
            for i in range(start, len(nums)):
                dfs(i, curr + nums[i], lst + [nums[i]])
            
        dfs(0, 0, [])
        return res