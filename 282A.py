X = 0
n = int(input())
for i in range(n):
    inp = input()
    X = X + (-1 if inp[1] == "-" else 1)

print(X)