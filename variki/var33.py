# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 2 == 0:
#         b = '10' + b
#     else:
#         b = '1' + b + '01'
#     r = int(b, 2)
#     if r < 30:
#         print(n)
    

# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('МИНУС'), repeat = 4):
#     s = ''.join(x)
#     s = s.replace('У', 'И').replace('Н', 'М').replace('С', 'М')
#     k += 1
#     if s.count('М') >= s.count('И'):
#         ans.append(k)
# print(max(ans))


# k = 0
# for s in open('files/09-38.txt'):
#     a = sorted([int(x) for x in s.split()])
#     a3 = sorted([x for x in a if a.count(x) == 3])
#     a2 = sorted([x for x in a if a.count(x) == 2])
#     a1 = sorted([x for x in a if a.count(x) == 1])
#     if len(a3) == 3 and len(a2) == 2 and len(a1) == 2:
#         if a3[-1] > a2[-1]:
#             if a3[-1] > a1[-1]:
#                 k += 1
#         else:
#             if a2[-1] > a1[-1]:
#                 k += 1
# print(k)

# from ipaddress import *
# ans = 0
# net = ip_network('136.36.240.16/255.255.255.248', 0)
# for ip in net:
#     t = f'{ip:b}'
#     if '101' not in t:
#         ans += 1
# print(ans)


# def f(x):
#     return (x%128==0) <= ((x%a!=0) <= (x%80!=0))
# for a in range(1000, 1, -1):
#     if all(f(x) for x in range(1, 1000)):
#         print(a)
#         break



# from functools import *
# @lru_cache(100)
# def f(n):
#     if n > 80000: return 100
#     return f(n+1)*n
# for i in range(80000, 1, -1): f(i)
# print((f(50)//100+f(53))//f(55))


# a = [int(x) for x in open('files/17_18957.txt')]
# am = max(a)
# ans = []
# for i in range(len(a) - 2):
#     if (((str(a[i]).count('0') == 0) + (str(a[i+1]).count('0') == 0) + (str(a[i+2]).count('0') == 0)) >= 2) and ((a[i]+a[i+1]+a[i+2]) < am//2):
#         ans.append(a[i] + a[i+1] + a[i+2])
# print(len(ans), max(ans))

# from re import *
# s = open('files/24_24895.txt').readline()
# nm = r'[1-9]+'
# rg = rf'{nm}([*+]{nm}){{39}}'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


from functools import *
@lru_cache(100)
def f(n):
    if n >= 21: return f(n-8)+1095
    return 10*(g(n-7)-36)
@lru_cache(100)
def g(n):
    if n >= 22560: return n//23 + 33
    return g(n+11) - 4
for i in range(22560, 1, -1): g(i)
for i in range(21, 600): f(i)
print(f(548))