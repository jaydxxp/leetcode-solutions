# Last updated: 02/12/2026, 23:05:05
1
2class Solution:
3    def addTwoNumbers(self, l1, l2):
4        dummy = ListNode(0)
5        curr = dummy
6        carry = 0
7
8        while l1 or l2 or carry:
9
10            a = l1.val if l1 else 0
11            b = l2.val if l2 else 0
12
13            total = a + b + carry
14
15            carry = total // 10
16            digit = total % 10
17
18            curr.next = ListNode(digit)
19            curr = curr.next
20
21            if l1:
22                l1 = l1.next
23
24            if l2:
25                l2 = l2.next
26
27        return dummy.next
28