n, k = map(int, input().split(" "))
contestants = list(map(int, input().split(" ")))
count = 0

for i in range(int(n)):
    if contestants[i] >= contestants[k - 1] and contestants[i] > 0:
        count += 1
    
print(count)