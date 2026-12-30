class Solution:
    def bulbSwitch(self, n: int) -> int:

        return math.isqrt(n)


"""
Very interesting problem.

Just think about k, where d_k is the number of divisors of k.
- d_k is even → the bulb turns off.
- d_k is odd → the bulb turns on.
But if d_k is odd, k must be a perfect square. Just count the perfect squares <= n.

Use isqrt(n) to avoid floating-point errors.

"""
