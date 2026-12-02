class Solution:
    def canAliceWin(self, n: int) -> bool:
        move = 10
        cnt = 0
        while n - move >= 0:
            n -= move
            move -= 1
            cnt += 1
        return cnt % 2 == 1
