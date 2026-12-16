def sum_k(s: str):
    return sum([int(c) for c in s])


class Solution:
    def digitSum(self, s: str, k: int) -> str:

        while len(s) > k:
            tmp = ""
            for i in range(0, len(s), k):
                if i + k < len(s):
                    print(i, i + k)
                    tmp += str(sum_k(s[i : i + k]))
                else:
                    tmp += str(sum_k(s[i:]))

            s = tmp
        return s
