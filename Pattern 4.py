class Solution:
    def pattern4(n):
        global num 
        a = 1
        num = 1
        for i in range (n):
            print (num * a * (i+1) )
            a = (a*10)+ 1
            


    n = int(input(""))

    pattern4(n)