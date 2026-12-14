class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        n = len(s2)
        if k > n:
            return False

        s1_f = [0] * 26
        wind_f = [0] * 26

        for idx in range(k):
            s1_f[ord(s1[idx]) - ord('a')] += 1
            wind_f[ord(s2[idx]) - ord('a')] += 1

        if s1_f == wind_f:
            return True

        for i in range(k, n):
            in_idx = ord(s2[i]) - ord('a')
            out_idx = ord(s2[i - k]) - ord('a')

            wind_f[in_idx] += 1
            wind_f[out_idx] -= 1

            if s1_f == wind_f:
                return True

        return False