n = int(input())

mat = []

c = 0

for i in range(n):
    x = input().split()
    mat.append([int(y) for y in x])
    c = (c + 1) if mat[i].count(1) > 1 else c

print(c)