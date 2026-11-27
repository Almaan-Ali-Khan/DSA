class Solution:
    def pattern7(n):
        a = 1
        for i in range (n):
            print (" "*(n-i-1),"*"*a)
            a += 2
    n = int(input(""))
    pattern7(n)