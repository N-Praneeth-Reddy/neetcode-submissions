class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s=[]
        res=[0]*len(temperatures)
        for i,num in enumerate(temperatures):
            while s and num>s[-1][0]:
                st,sind = s.pop()
                res[sind] = i-sind
            s.append((num,i))
        return res
        