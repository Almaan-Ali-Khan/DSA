class Solution:
    def pattern3(n):
        global num 
        a = 1
        num = 1
        for _ in range (n):
            print (num)
            
            num *= 10
            a += 1
            num += a

    n = int(input(""))

    pattern3(n)