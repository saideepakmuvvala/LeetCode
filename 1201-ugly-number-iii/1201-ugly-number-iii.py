class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        def lcm(x, y):
            return (x * y) // gcd(x, y)

        from math import gcd

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        low = 1
        high = n * min(a, b, c)

        while low < high:
            mid = (low + high) // 2

            count = (
                mid // a
                + mid // b
                + mid // c
                - mid // ab
                - mid // bc
                - mid // ac
                + mid // abc
            )

            if count >= n:
                high = mid
            else:
                low = mid + 1

        return low