import array as arr

t = int(input(""))

for _ in range(t):
    n = int(input(''))
    a = arr.array('i', map(int, input("").split()))

    total = sum(a)
    tot = 0
    x = a[0]

    for i in range(1, n-1):
        y = 0


        for j in range(i, n - 1):
            y = y +a[j]
            z = total - x-y

            if y == x * z:
                tot += 1

        x += a[i]

    print(tot)