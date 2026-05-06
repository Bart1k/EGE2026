# for n in range(1, 1000):
#     b = bin(n)[2:]
#     x = str(b.count('1') % 2)
#     b += x
#     b += x
#     r = int(b, 2)
#     if r > 253:
#         print(n)
#         break

# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('АПРЕЛЬ'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if k % 2 == 0 and s[0] not in 'РЬ' and s.count('Л') >= 2:
#         ans.append(k)
# print(max(ans))


# k = 0
# for s in open('files/09-37.txt'):
#     a = sorted([int(x) for x in s.split()])
#     if a[3] < a[0] + a[1] + a[2] and a[0] + a[3] != a[1] + a[2]:
#         k += 1
# print(k)


# from functools import *
# @lru_cache(100)
# def f(n):
#     if n < 10: return 3
#     return (n+4)*f(n-5)
# for i in range(10, 257500): f(i)
# t = (f(257487)//683 + 67*f(257477))//f(257472)
# print(t)


# s = open('files/24_28765.txt').readline()
# l = k = m = 0
# for r in range(len(s)):
#     if s[r-1] + s[r] == 'BC': k += 1
#     while k > 180:
#         if s[l] + s[l+1] == 'BC': k -= 1
#         l += 1
#         m = max(m, r-l+1)
# print(m)



# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# k = 0
# for n in range(700001, 802000):
#     if k == 5: break
#     d = div(n)
#     d1 = sorted([x for x in d if x % 10 == 7 and x != 7])
#     if len(d) > 0 and len(d1) > 0:
#         print(n, d1[0])
#         k += 1


# from collections import Counter
# f = open('files/26_17643.txt')
# n = int(f.readline())
# a = []
# sm = 0
# for i in f:
#     x, y, z = [int(x) for x in i.split()]
#     sm += y
#     a.append([x,y, z])
# sa = sm/n
# good = [x for x in a if x[1] > sa]
# bad = [x for x in a if x[1] < sa]
# sor = []
# for j in range(len(good)):
#     if good[j][2] == 0:    
#         sor.append(good[j][0])

# counter = Counter(sor)
# max_count = max(counter.values())
# #print(max_count)
# result = []
# for element, count in counter.items():
#     if count == max_count:
#         result.append(element)

# print(result) 
# ans = []
# for i in good:
#     if i[0] == 51786 and i[2] == 0:
#        ans.append(i[1])
# #print(sum(ans)) 
# #print(ans)
# pro = []
# for i in a:
#     if i[0] == 51786 and i[2] == 1:
#         pro.append(i)
# #print(len(pro))



# A = [[], []]
# for s in open('files/27_A_28766.txt'):
#     x, y, t = s.split()
#     x, y = float(x), float(y)
#     a, b, c = t[0], t[1], t[2:]
#     if y > 8: A[0].append([x, y, a+c])
#     else: A[1].append([x, y, a+c])
# B = [[], [], []]
# for s in open('files/27_B_28766.txt'):
#     x, y, t = s.split()
#     x, y = float(x), float(y)
#     a, b, c = t[0], t[1], t[2:]
#     if x > 24 and y < 15: B[0].append([x, y, a+c])
#     if y < 22 and x < 20: B[1].append([x, y, a+c])
#     if y > 22: B[2].append([x, y, a+c])

# def dist(p1, p2):
#     x1, y1, t1 = p1
#     x2, y2, t2 = p2
#     return ((x2-x1)**2 + (y2-y1)**2)**0.5
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# c1a = centr(A[0])
# c2a = centr(A[1])
# c1b = centr(B[0])
# c2b = centr(B[1])
# c3b = centr(B[2])
# #print([len(cl) for cl in A]) #A[0]
# spa1 = [dist(c1a, p) for p in A[0]+A[1] if p[2] == 'YIII']
# a1 = min(spa1)*10000
# a2 = max(spa1)*10000
# #print(int(a1), int(a2))#4940 74302
# spb0 = [p for p in B[0] if p[2] == 'ZI']
# spb1 = [p for p in B[1] if p[2] == 'ZI']
# spb2 = [p for p in B[2] if p[2] == 'ZI']
# r0 = [dist(p, p1) for p in spb0 for p1 in spb0 if p != p1]
# r1 = [dist(p, p1) for p in spb1 for p1 in spb1 if p != p1]
# r2 = [dist(p, p1) for p in spb2 for p1 in spb2 if p != p1]
# r = r0+r1+r2
# b1 = min(r)*10000
# #print(int(b1)) #1035
# #print(len(r0), len(r1), len(r2))#c1b, c2b
# b2 = int(dist(c1b, c2b)*10000)
# #print(b2)#125591



x = 2*2187**567 + 729**566 - 2*243**565 + 81**564 - 2*27**563 - 6561
k = 0 
while x > 0:
    d = x % 27
    if d > 9 and d % 2 == 0:
        k += 1
    x //= 27
print(k)