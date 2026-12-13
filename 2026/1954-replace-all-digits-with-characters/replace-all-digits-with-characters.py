class Solution:
    def shift(self, c, i):
        res = chr(ord(c) + i)
        return min(res, "z")

    def replaceDigits(self, s: str) -> str:
        s = list(s)
        for i in range(1, len(s), 2):
            s[i] = self.shift(s[i - 1], int(s[i]))
        return "".join(s)