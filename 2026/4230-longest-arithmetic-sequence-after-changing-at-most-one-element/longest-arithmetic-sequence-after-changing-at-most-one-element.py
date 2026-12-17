class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:

        diff = []

        for i in range(1, len(nums)):
            res = nums[i] - nums[i - 1]
            diff.append(res)

        cur = 1
        left = [1]

        for i in range(1, len(diff)):
            if diff[i] == diff[i - 1]:
                cur += 1
                left.append(cur)
            else:
                cur = 1
                left.append(cur)

        cur = 1
        right = [1]
        for i in range(len(diff) - 1, 0, -1):
            if diff[i] == diff[i - 1]:
                cur += 1
                right.append(cur)
            else:
                cur = 1
                right.append(cur)

        right.reverse()

        ans = min(max(left) + 2, len(nums))

        for i in range(len(diff) - 1):
            total = diff[i] + diff[i + 1]
            if total % 2 != 0:
                continue
            d = total // 2

            L = R = 0

            # Kiem tra ben trai
            if i > 0 and diff[i - 1] == d:
                L = left[i - 1]

            # Kiem tra ben phai
            if i + 2 < len(diff) and diff[i + 2] == d:
                R = right[i + 2]

            ans = max(ans, L + 2 + R + 1)

        return ans
