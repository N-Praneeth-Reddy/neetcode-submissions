class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for st in strs:
            freq = [0]*26
            for chr in st:
                freq[ord(chr)-ord('a')] += 1
            if tuple(freq) in d:
                d[tuple(freq)].append(st)
            else : d[tuple(freq)] = [st]
        res = list(d.values())
        return res

        