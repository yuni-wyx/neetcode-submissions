class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i):
            if i == len(nums):
                res.append(subset.copy())
                return

            subset.append(nums[i])
            dfs(i+1)

            subset.pop()

            dfs(i+1)

        dfs(0)
        return res
        
# append = 往前走一步；dfs = 探索這條路；pop = 退回上一個岔路；下一個 dfs = 走另一條路。
# 每個元素選或不選