#5)
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%3) + s
#         x //= 3
#     return s
# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if b.count('2') % 2 == 0:
#         t = [int(t) for t in b]
#         sm = min(t) + max(t)
#         b += cc(sm)
#     else:
#         t = [int(t) for t in b]
#         tm = t[0] + t[-1]
#         b += cc(tm)
#     r = int(b, 3)
#     if r % 2 == 0 and r > 650:
#         ans.append(r)
# print(min(ans))


#13)
# from ipaddress import *
# net = ip_network('172.30.160.0/255.255.240.0', 0)
# k = 0
# for ip in net:
#     t = bin(int(ip))[2:].zfill(32)
#     if t[8:16].count('0') != t[16:24].count('0') and t[0:8].count('1') == t[24:32].count('1'):
#         k += 1
# print(k)

#14)
# N = 7**90 + 7**36
# ans = []
# for y in range(1, 3000):
#     for z in range(1, 3000):
#         x = N - y - z        
#         if x % (7**4) != 6*7**3 + 5*7**2:  # 2303
#             continue
#         k = 0
#         temp = x
#         while temp > 0:
#             if temp % 7 == 0:
#                 k += 1
#             temp //= 7           
#         if k == 56:
#             ans.append(y + z)

# print(max(ans))

#15)
def f(x):
    return (7*x + 12 < 456789) and (a < 3*x + 5180)

for a in range(0, 100000):
    if any(f(x) == 0 for x in range(1, 1000)):
        print(a)
        break

#24)
# s = open('files/24_124.txt').readline()
# m = 2
# for c in '13579': s = s.replace(c, '1')
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r]
#         if c[0] == '1' or c[-1] == '1' or c.count('1')+c.count('0')+c.count('2')+c.count('4')+c.count('6')+c.count('8') > 2 or len(set(c)) > 3: break
#         if c[0] in '02468' and c[-1] in '02468' and c[0] != c[-1] and len(set(c)) == 3:
#             m = max(m, len(c))
# print(m)
