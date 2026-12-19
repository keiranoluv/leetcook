class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        start = 0
        for word in words:
            step = len(word)
            if word == s[start : start + step]:
                start = start + step
                print(word)
                if start == len(s):
                    return True
            else:
                return False

        if start < len(s):
            return False
