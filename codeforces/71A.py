n = int(input())
words = []
for i in range(n):
    s = input()
    words.append(s)

nw = []
for i in words:
    if len(i) <= 10:
        nw.append(i)
    else:
        i = i[0] + str(len(i) - 2) + i[-1]
        nw.append(i)
for i in nw:
    print(i)
