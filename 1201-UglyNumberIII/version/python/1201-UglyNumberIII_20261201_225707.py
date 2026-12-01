# Last updated: 01/12/2026, 22:57:07
1class Solution:
2    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
3        lab = math.lcm(a, b)
4        lac = math.lcm(a, c)
5        lbc = math.lcm(b, c)
6        labc = math.lcm(lab, c)
7        def countUgly(x: int) -> int:
8            return (
9                x // a
10                + x // b
11                + x // c
12                - x // lab
13                - x // lac
14                - x // lbc
15                + x // labc
16            )
17
18        lo, hi = 1, 2 * 10**9
19        while lo < hi:
20            mid = (lo + hi) // 2
21            if countUgly(mid) >= n:
22                hi = mid
23            else:
24                lo = mid + 1
25        return lo