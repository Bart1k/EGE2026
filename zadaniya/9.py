#1)
# ans = []
# k = 0
# for s in open('files/09-1.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     a2 = [x for x in a if a.count(x) == 3]
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a2) == 6 and len(a1) == 1 and sum(a2)/6 < a1[0]:
#         ans.append(k)
# print(max(ans))

#2)
# k = 0
# for s in open('files/09-2.txt'):
#     a = sorted([int(x) for x in s.split()])
#     a2 = sorted([x for x in a if a.count(x) == 3])
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a2) == 6 and len(a1) == 1 and a2[-1] > a1[0]:
#         k += 1
# print(k)

#3)
# ans = []
# k = 0
# for s in open('files/09-3.txt'):
#     a = [int(x) for x in s.split()]
#     asor = sorted([int(x) for x in s.split()])
#     asor = asor[::-1]
#     k += 1
#     if k == 2:
#         print(sum(asor))

#4)
# ans = []
# k = 0
# for s in open('files/09-4.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     a2 = [x for x in a if a.count(x) == 3]
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a2) == 3 and len(a1) == 3 and a2[0] > sum(a1)/3:
#         ans.append(k)
# print(max(ans))

#5)
# ans = []
# k = 0
# for s in open('files/09-5.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = sorted([x for x in a if a.count(x) == 1])
#     if len(a2) == 4 and len(a1) == 3 and sum(a2)/4 < max(a1):
#         ans.append(k)
# print(min(ans))

#6)
# k = 0
# for s in open('files/09-6.txt'):
#     a = [int(x) for x in s.split()]
#     a3 = [x for x in a if a.count(x) == 3]
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = [x for x in a if a.count(x) == 1]
    
#     if len(a3) == 3 and len(a2) == 2 and len(a1) == 2:
#         if a3[0] > a2[0] and a3[0] > max(a1):
#             k += 1
#         elif a3[0] < a2[0] and a2[0] > max(a1):
#             k += 1
# print(k)



def f(c, e):
    p = str(c)
    if c > e: return 0
    if c == e: return 1
    return f(c+2, e)+f(c+3, e)+f(int(p+'1'), e)
print(f(3,12)*f(12,25))