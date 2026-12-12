class Solution:
    def trap(self, height: List[int]) -> int:
        pre,suf,pmax,smax = [],[],0,0
        water = 0
        for n in height:
            pmax = max(n,pmax)
            pre.append(pmax)
        for n in height[::-1]:
            smax = max(n,smax)
            suf.append(smax)
        suf.reverse()
        for i,a in enumerate(height):
            water += (min(pre[i],suf[i])-a)
        return water



        