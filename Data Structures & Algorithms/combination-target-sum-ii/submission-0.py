class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        res = []
        path = []

        candidates.sort()

        def dfs(start, remaining):
            
            if remaining == 0:
                res.append(path.copy())
                return
            
            for i in range(start, len(candidates)):
                # 跳過同一層的重複數字
                if i > start and candidates[i] == candidates[i-1]:
                    continue

                # 排序後，後面的數字只會更大
                if candidates[i] > remaining:
                    break
                
                path.append(candidates[i])
                dfs(i+1, remaining - candidates[i])

                path.pop()
        
        dfs(0, target)
        return res

# 每個元素最多一次，同層跳過重複值