num = int(input(""))

for _ in range(num):

    a = int(input(''))
    b = str(input(""))

    c = list(b)

    for i in range (len(c)-2,-1,-1):

        while (i+1)< len(c):
            if c[i] == c[i+1]:
                break


            if c[i] != c[i+1]:
                c.pop(i+1)
            
    print(len(c))