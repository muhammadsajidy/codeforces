a, b = map(int, input().split())

curr = b
path = []

while curr >= a:
    path.append(curr)
    if curr == a:
        break
    if curr % 10 == 1:
        curr = (curr - 1) // 10
    elif curr % 2 == 0:
        curr //= 2
    else:
        break

if curr != a:
    print("NO")
else:
    print("YES")
    print(len(path))
    print(*reversed(path))
