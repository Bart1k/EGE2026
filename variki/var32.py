# from ipaddress import *

# ans = set()
# for a in range(0, 256):
#     net = ip_network(f'217.109.{a}.94/255.255.254.0', 0)
#     ok = True  
#     for ip in net:
#         b = f'{int(ip):032b}' 
#         if b[:16].count('0') > b[16:].count('0'):  
#             ok = False
#             break
#     if ok:
#         ans.add(a)
# print(max(ans))




from functools import *

def f(n):
    if n >= 3000: return n
    return n + x + f(n+2)

for x in range(-10_000, 10_000):
    if f(2984) - f(2988) == 5916:
        print(x)
        break