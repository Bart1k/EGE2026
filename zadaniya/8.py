# from itertools import *

# ans = []
# k = 0
# for x in product('ЕИОРТЯ', repeat = 6):
#     s = ''.join(x)
#     k += 1
#     if k % 2 != 0 and s[0] not in 'РТЯ' and s.count('И')>= 2:
#         ans.append(k)
# print(max(ans))

# from itertools import *

# ans = []
# k = 0
# for x in product('АКОРСТ', repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if k % 2 != 0 and s[0] not in 'АЛ' and s.count('С') == 1:
#         ans.append(k)
# print(max(ans))

# from itertools import *

# ans = []
# k = 0
# for x in product('АВНРЬЯ',repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if s[0] != 'Я' and 'ЯЯ' not in s and s.count('Ь')<=1:
#         ans.append(k)
# print(max(ans))

# from itertools import *
# k = 0
# for x in product('ДГИАШЭ', repeat = 5):
#     s = ''.join(x)
#     s = s.replace('И', 'А').replace('Э', 'А')
#     s = s.replace('Г', 'Д').replace('Ш', 'Д')
#     if s[0] != 'А' and s[-1] != 'Д':
#         k += 1
# print(k)
    
# from itertools import *
# ans = []
# k = 0
# for x in product(sorted('ПОБЕДА'), repeat = 6):
#     s = ''.join(x)
#     k += 1
#     if k % 2 == 0 and s[0] == 'О' and s.count('П') == 1 and s.count('О') == 1 and s.count('Б') == 1 and s.count('Е') == 1 and s.count('Д') == 1 and s.count('А') == 1:
#         ans.append(k)
# print(max(ans))


# from itertools import *
# k = 0
# for x in permutations('0123456789', 4):
#     s = ''.join(x)
#     if s[0] != '0':
#         s = s.replace('3', '1').replace('5', '1').replace('7', '1').replace('9', '1')
#         s = s.replace('4', '2').replace('8', '2').replace('6', '2')
#         if '11' not in s and '22' not in s and '02' not in s and '20' not in s:
#             k += 1
# print(k)

# from itertools import *
# ans = []
# k = 0
# for x in product(sorted('АЛГОРИТМ'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if k % 2 == 0 and s[0] not in 'ТР' and s.count('И')>=2:
#         ans.append(k)
# print(max(ans))


from itertools import *
k = 0
for x in product('МАШИН', repeat = 6):
    s = ''.join(x)
    if (s.count('М') >= 1 or s.count('Ш')>= 1 or s.count('Н') >= 1) and (s.count('A') + s.count('И') == 1):
        k += 1
print(k)