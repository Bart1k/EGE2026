# from itertools import *

# k = 0
# for x in product('012345678', repeat = 7):
#     s = ''.join(x)
#     if s[0] != '0':
#         if s[0] not in '1357' and int(s[-1]) % 3 != 0 and s.count('6') >= 1:
#             k += 1
# print(k)

from itertools import *

# k = 0
# for x in product('0123456789abcde', repeat = 5):
#     s = ''.join(x)
#     for c in 'abcde': s = s.replace(c, 'a')
#     if s[0] != '0':
#         if s.count('8') == 1 and s.count('a') >= 2:
#             k += 1
# print(k)

# k = 0
# ans = []
# for x in product(sorted("ПЛЮШКА"), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if s.count('Ю') <= 1 and 'ШШ' not in s:
#         ans.append(k)
# print(max(ans))