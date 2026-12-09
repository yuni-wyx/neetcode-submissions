class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = []
        path = []

        def dfs():
            if len(path) == len(nums):
                res.append(path.copy())
                return

            for num in nums:
                if num in path:
                    continue
                # 因為每個數字只能用一次

                path.append(num) # 選擇
                dfs() # 探索
                path.pop() # 撤銷
        
        dfs()
        return res

# 產生n!結果
# 每個數字只能用一次，但順序不同算不同答案
# Recursion 負責「往下走」，Backtracking 負責「退回來換條路」