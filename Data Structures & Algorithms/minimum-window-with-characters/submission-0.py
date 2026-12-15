class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t=="": return ""
        count_t, wind = {},{}

        for c in t:
            count_t[c] = 1+ count_t.get(c,0)
        have , need = 0, len(count_t)
        l=0
        res,reslen = [-1,-1], float("infinity")

        for r in range(len(s)):
            c = s[r]
            wind[c] = 1+ wind.get(c,0)
            if c in count_t and wind[c]==count_t[c]:
                have+=1
            while have == need:
                if (r-l+1)<reslen:
                    res = [l,r]
                    reslen = (r-l+1)
                
                wind[s[l]]-=1
                if s[l] in count_t and wind[s[l]]< count_t[s[l]]:
                    have-=1
                l+=1
        l,r = res
        return s[l:r+1] if reslen is not float("infinity") else ""
        

        