line1 = input().lower()
line2 = input().lower()

if line1 < line2:
    print(-1)
elif line1 == line2:
    print(0)
else:
    print(1)