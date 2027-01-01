# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        L, R = 0, n
        while L < R:
            mid = (L + R) // 2
            if isBadVersion(mid):  # Mid is bad version -> First bad version is left
                R = mid
            else:  # Mid is good version -> First bad version is right
                L = mid + 1

        return L
