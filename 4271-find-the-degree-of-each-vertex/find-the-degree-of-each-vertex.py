class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        """
        Results are sum of each columns
        """

        return [sum(matrix) for matrix in zip(*matrix)]
