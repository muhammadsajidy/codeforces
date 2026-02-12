t = int(input())

def restore_favourite_sequence(seq):
    i, j = 0, len(seq) - 1
    fav = []
    while i <= j:
        if i == j:
            fav.append(seq[i])
            break
        fav.append(seq[i])
        fav.append(seq[j])
        i += 1
        j -= 1
    return fav

while t > 0:
    n = int(input())
    seq = list(map(int, input().split()))
    for s in restore_favourite_sequence(seq):
        print(s, end=" ")
    t -= 1