class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        answer = [1] * n

        prefix = 1

        for i in range(n):
            answer[i] = prefix 
            prefix *= nums[i]
            # answer = [1, 1, 2, 8]

        suffix = 1

        for i in range(n-1, -1, -1):
            # index 3, 2, 1, 0
            # answer [8, 2, 1, 1]
            answer[i] *= suffix
            suffix *= nums[i]
            # suffix = [1, 6, 24, 48]
            # answer = [8, 12, 24, 48]

        return answer