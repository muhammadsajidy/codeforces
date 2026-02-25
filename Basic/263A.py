matrix = []

for i in range(5):
    row = list(map(int, input().split()))
    matrix.append(row)

moves = 0

for i in range(5):
    if 1 in matrix[i]:
        moves = abs(2 - i) + abs(2 - matrix[i].index(1))
        break

print(moves) 