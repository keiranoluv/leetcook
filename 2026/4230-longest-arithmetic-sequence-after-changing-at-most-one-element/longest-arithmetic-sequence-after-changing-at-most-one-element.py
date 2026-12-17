class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        diff = [b - a for a, b in zip(nums, nums[1:])]
        m = len(diff)

        left = [1] * m
        right = [1] * m

        for i in range(1, m):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(m - 2, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(max(left) + 2, len(nums))

        for i in range(m - 1):
            total = diff[i] + diff[i + 1]
            if total % 2:
                continue

            d = total // 2
            L = left[i - 1] if i > 0 and diff[i - 1] == d else 0
            R = right[i + 2] if i + 2 < m and diff[i + 2] == d else 0

            ans = max(ans, L + R + 3)

        return ans