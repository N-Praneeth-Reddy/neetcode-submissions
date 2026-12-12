class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxlen = 0
        l=0
        mp ={}

        for r in range(len(s)):
            if s[r] in mp:
                l = max(mp[s[r]]+1,l)
            mp[s[r]] = r
            maxlen = max(maxlen,r-l+1)
        return maxlen

        