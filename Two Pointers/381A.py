n = int(input())
cards = list(map(int, input().split()))

sereja, dima = 0, 0

i, j = 0, n - 1

turn = 0

while i <= j:
    pick = 0
    if cards[i] < cards[j]:
        pick = cards[j]
        j -= 1
    else:
        pick = cards[i]
        i += 1

    if turn == 0:
        sereja += pick
        turn = 1
    else:
        dima += pick
        turn = 0

print(sereja, dima)