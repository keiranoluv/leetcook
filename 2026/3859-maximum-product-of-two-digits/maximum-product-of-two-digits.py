class Solution:
    def maxProduct(self, n: int) -> int:
        digits = [int(x) for x in str(n)]
        digits.sort(reverse=True)
        return digits[0] * digits[1]
