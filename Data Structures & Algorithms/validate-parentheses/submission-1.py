class Solution:
    def isValid(self, s: str) -> bool:
        d = {']':'[',')':'(','}':'{'}
        l=[]
        for st in s:
            if st not in d:
                l.append(st)
            else:
                if l and d[st]==l[-1]:
                    del l[-1]
                else : return False
        return not l
        