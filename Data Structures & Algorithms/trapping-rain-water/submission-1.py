class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        pre,suf = [0]*n,[0]*n
        water = 0
        pre[0] = height[0]
        for i in range(1,n):
            pre[i] = max(pre[i-1],height[i])
        suf[n-1] = height[n-1]
        for i in range(n-2,-1,-1):
            suf[i] = max(suf[i+1],height[i])

        for i,a in enumerate(height):
            water += (min(pre[i],suf[i])-a)
        return water



        