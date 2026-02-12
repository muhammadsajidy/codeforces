t = int(input())

def shortest_possible_length(s):
    i, j = 0, len(s) - 1
    while i <= j:
        if s[i] == s[j]:
            return j - i + 1
        i += 1
        j -= 1

    return 0

while t > 0:
    n = int(input())
    s = input()
    print(shortest_possible_length(s))
    t -= 1