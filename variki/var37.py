# def f(n):
#     if n == 247557: return 2*247563
#     return (n+3)*f(n-3)
# print( (f(247563)/519 - 477*f(247560))/f(247557) )


f = open('files/26_4__94fik.txt')
n, k = [int(x) for x in f.readline().split()]
min_moch = [int(f.readline()) for i in range(n)]
a = []
for i in f:
    moch, st = [int(x) for x in i.split()]
    a.append([moch, st])
a.sort()

norm = []
while len(a) > 0:
    norm.append(a[0])
    a = [x for x in a if x[0] != a[0][0]]

norm.sort(key = lambda x: (x[1], -x[0]))
sale = []
otv = []
for x in min_moch:
    for moch, st in norm:
        if moch >= x:
            otv.append(moch)
            sale.append(st)
            break

print(min(otv), sum(sale))