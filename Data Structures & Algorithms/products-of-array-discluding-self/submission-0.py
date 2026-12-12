class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n == 0:
            return []
        pre_prod = [1] * n
        for i in range(1, n):
            pre_prod[i] = pre_prod[i - 1] * nums[i - 1]

        suf_prod = [1] * n
        for j in range(n - 2, -1, -1):
            suf_prod[j] = suf_prod[j + 1] * nums[j + 1]
            
        result = [pre_prod[i] * suf_prod[i] for i in range(n)]
        return result

        
        