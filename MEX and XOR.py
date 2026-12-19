t = int(input())
for _ in range(t):
    n = int(input(''))
    a = []
    
    if n % 4 == 3:
        print(0)

    elif n % 4 == 0 or n == 1:
        print(1)


    else:
        print(2)