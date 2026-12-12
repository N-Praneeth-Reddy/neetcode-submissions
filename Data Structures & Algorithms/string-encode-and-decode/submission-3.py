class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        elif strs ==[""]:
            return "[]"
        return "|".join(strs)

    def decode(self, s: str) -> List[str]:
        if s=="":
            return []
        elif s=="[]":
            return [""]
        res = []
        word = ""
        for i in s:
            if i=="|":
                res.append(word)
                word = ""
                continue
            word+=i
        res.append(word)
        return res
