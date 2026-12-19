import math

t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    
    if a == b:
        print(-1)

    else:
        c = 10**9
        for n in (a, b):
            
            for i in range(1, math.isqrt(n)+1):

                if n % i == 0:
                    for d in (i, n//i):

                        if math.gcd(a, d) != math.gcd(b, d):

                            c = min(c, d)

        print(c)