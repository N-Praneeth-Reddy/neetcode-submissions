class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        li = set(nums)
        l = list(sorted(li))
        maxi = 1
        cnt=1
        for i in range(len(l)-1):
            if l[i+1]-l[i]==1:
                cnt+=1
            else:
                cnt=1
            maxi = max(maxi,cnt)
        return maxi
    


        