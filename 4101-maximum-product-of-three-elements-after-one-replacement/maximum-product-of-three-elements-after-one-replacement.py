class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        new_list = [abs(x) for x in nums]
        new_list.sort(reverse=True)

        return new_list[0] * new_list[1] * int(1e5)
