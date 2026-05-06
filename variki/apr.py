# s = open('files/24_27634.txt').readline()
# l = k = 0
# m = []
# for r in range(len(s)):
#     if s[r] == 'Z': k += 1
#     while k >= 270:
#         m.append(r-l+1)
#         if s[l] == 'Z': k -= 1
#         l += 1
# print(min(m))


# from functools import *
# @lru_cache(None)
# def f(n):
#     if n == 1: return 1
#     if n > 1: return n*f(n-1)
# for i in range(2, 5030): f(i)
# t = (f(2024)-5*f(2023))//f(2022)
# print(t)


# for x in range(1, 10000):
#     if x % 25 == 0 and x % 60 == 0:
#         print(x)


# from ipaddress import *
# net = ip_network('172.16.96.0/255.255.224.0', 0)
# k = 0
# for ip in net:
#     t = f'{ip:b}'
#     if t.count('1') % 2 == 0:
#         k += 1
# print(k)


for x in range(1, 100):
    if 192*960*x < 104*2**13:
        print(x)
print(2**4)