from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        d = deque()
        res = []
        for i in range(k):
            while len(d)>0 and nums[d[-1]]<=nums[i]:
                d.pop()
            d.append(i)
        for i in range(k,len(nums)):
            res.append(nums[d[0]])
            while len(d)>0 and d[0]<=(i-k):
                d.popleft()
            
            while len(d)>0 and nums[d[-1]]<=nums[i]:
                d.pop()
            d.append(i)
        res.append(nums[d[0]])
        return res

        

        