num = int(input(""))
a = "1"
for i in range (num):
    print (a," "*(num-i-1)*2,a[::-1])
    a += str(i+2)
