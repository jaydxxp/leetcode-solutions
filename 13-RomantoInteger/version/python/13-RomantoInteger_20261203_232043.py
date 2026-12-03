# Last updated: 03/12/2026, 23:20:43
1class Solution:
2    def romanToInt(self, s: str) -> int:
3        mp = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
4        total=0
5        for i in range(len(s)):
6            if i+1 < len(s) and mp[s[i]] < mp[s[i+1]]:
7                total-=mp[s[i]]
8            else:
9                total+=mp[s[i]]
10        return total