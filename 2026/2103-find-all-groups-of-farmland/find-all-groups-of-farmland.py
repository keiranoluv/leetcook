class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        print(m, n)

        ans = []
        for i in range(m):
            for j in range(n):
                if (
                    (land[i][j] == 1)
                    and ((j - 1 < 0) or land[i][j - 1] == 0)
                    and ((i - 1 < 0) or land[i - 1][j] == 0)
                ):
                    D, R = 1, 1
                    while j + R < n and land[i][j + R] == 1:
                        R += 1
                    while i + D < m and land[i + D][j] == 1:
                        D += 1

                    ans.append([i, j, i + D - 1, j + R - 1])

        return ans


"""
This problem can be solved with a graph traversal such as DFS or BFS.
Instead, I'll use a special property of the input: no two farmland groups are adjacent.
In other words, no farmland cell in one group is 4-directionally adjacent to a farmland cell in a different group.
"""
