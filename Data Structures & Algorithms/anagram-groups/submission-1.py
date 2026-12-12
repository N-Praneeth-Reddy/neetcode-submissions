class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for st in strs:
            freq = [0]*26
            for chr in st:
                freq[ord(chr)-ord('a')] += 1
            k = tuple(freq)
            d[k].append(st)
        res = list(d.values())
        return res

        