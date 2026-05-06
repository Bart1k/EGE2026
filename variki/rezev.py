# from itertools import *

# tab = '345 467 14 123567 147 24 245'.split()
# pic = 'af ag bg bc cg cd dg de eg ef fg'.split()

# for var in permutations('abcdefg'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

from itertools import *

def f(x, y, z, w):
    return not(y <= (x == z)) and (w <= x)

for a1, a2, a3, a4, a5, a6, a7 in product([0, 1], repeat = 7):
    table = [(a1, 0, 0, a2), (0, a3, 0, a4), (a5, 1, a6, a7)]
    if len(table) == len(set(table)):
        for p in permutations('xyzw'):
            if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
                print(*p)