t = int(input(""))

for _ in range(t):
    n, x = map(int, input("").split())
    a = list(map(int, input("").split()))
    
    maximum = 0
    out = 0
    s = 0
    a2 = []

    for i in a:
        
        maximum = max(maximum, i)
        out += maximum
        s += max(x, maximum)
        a2.append(max(x + s , out + max(maximum,x)))


    print(*a2)