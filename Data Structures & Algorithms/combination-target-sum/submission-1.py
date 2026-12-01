class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        nums.sort()

        def dfs(i, lst, total):
            if total > target:
                return
            elif total == target:
                res.append(lst.copy())

            for j in range(i, len(nums)):
                lst.append(nums[j])
                dfs(j, lst, total+nums[j])
                lst.pop()

        dfs(0, [], 0)
        return res
        