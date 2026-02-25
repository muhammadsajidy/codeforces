n, m = map(int, input().split())

t = 0

while m > n:
    if m % 2 == 0:
        m //= 2
    elif m % 2 == 1: 
        m += 1
    t += 1

t += (n - m)
print(t)