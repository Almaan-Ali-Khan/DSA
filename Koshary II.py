num = int(input(''))

for _ in range(num):
    x, k = map(int, input('').split())
     

    max = ((k+1)//2 * 3) + ((k//2)* 2)
    min = ((k+1)//2 * 1) + ((k//2)* 2)

    if x >= min and x <= max:
        print ('YES')
    else:
        print ('NO')