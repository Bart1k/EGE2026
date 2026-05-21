# clA = [[], []]
# for s in open('fileA'):
#     x, y = [float(d) for d in s.split()]
#     if y > 10:
#         clA[0].append([x, y])
#     else:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('fileB.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y > 10:
#         clB[0].append([x, y])
#     if y < 10:
#         clB[1].append([x, y])
#     if x < 0:
#         clB[2].append([x, y])
# from math import dist
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# cenA = [centr(cl) for cl in clA]
# px = min(x for x,y in cenA)#мин из абсцисс центров кластеов
# py = min(y for x, y in cenA)#мин из ординат центров кластеов
# print(int(px*10000), int(py*10000))

# print([len(cl) for cl in clB]) #смотрим макс и мин кол-во точек в кластеров в B(пусть в первом мин а во втором макс)
# cenB = [centr(cl) for cl in clB]
# q1 = dist(cenB[0], cenB[1]) #расстояние между центрами кластеров с мин и макс кол-вом точек

# def max_ras(cl):#функция,чтобы найти центр,а возвращаем макс расстояние от центра до какой точки из кластеров
#     cen = centr(cl)
#     return max(dist(cen, p) for p in cl)
# q2 = max(max_ras(cl) for cl in clB)
# print(int(q1*10000), int(q2*10000))


#2тип
# clA = [[], []]
# for s in open('fileA.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y > 15:
#         clA[0].append([x, y])
#     else:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('fileB.txt'):
#     x, y = [float(d) for d in s.split()]
#     if x < 10:
#         clB[0].append([x, y])
#     if x > 10:
#         clB[1].append([x, y])
#     if y < 0:
#         clB[2].append([x, y])
# from math import dist
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# cenA = [centr(cl) for cl in clA]
# px = sum(x for x,y in cenA)
# py = sum(y for x, y in cenA)
# print(int(px*10000), int(py*10000))


# def minras(cl1, cl2): #мин растсояние между двумя кластерами
#     m = []
#     for p1 in cl1:
#         for p2 in cl2:
#             m.append(dist(p1, p2))
#     return min(m)
# def maxras(cl1, cl2): #макс растсояние между двумя кластерами
#     m = []
#     for p1 in cl1:
#         for p2 in cl2:
#             m.append(dist(p1, p2))
#     return max(m)
# q1 = min(minras(clB[0], clB[1]), minras(clB[0], clB[0]),minras(clB[1], clB[2]))
# q2 = max(maxras(clB[0], clB[1]), maxras(clB[0], clB[0]),maxras(clB[1], clB[2]))
# print(int(q1*10000), int(q2*10000))


#3 тип
# clA = [[], []]
# for s in open('files/27A-1.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y < 15:
#         clA[0].append([x, y])
#     else:
#         clA[1].append([x, y])
# from math import dist
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# cenA = [centr(cl) for cl in clA]
# px = min(x for x,y in cenA)
# py = min(y for x, y in cenA)
# print(abs(int(px*10000)) , abs(int(py*10000)))

# clB = [[], [], []]
# for s in open('files/27B-1.txt'):
#     x, y = [float(d) for d in s.split()]
#     if x > 40:
#         clB[0].append([x, y])
#     if y < 35 and y > 20 and x > 20:
#         clB[1].append([x, y])
#     if y < 15 and x < 20:
#         clB[2].append([x, y])
# cenB= [centr(cl) for cl in clB]
# print([len(cl) for cl in clB])
# q1 = dist(cenB[0], cenB[2])
# def max_ras(cl):
#     cen = centr(cl)
#     return max(dist(cen, p) for p in cl)
# q2 = max(max_ras(cl) for cl in clB)
# print(int(q1*10000), int(q2*10000))




# clA = [[], []]
# for s in open('files/27A-2.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y < 25 and y > 0 and x > - 20:
#         clA[0].append([x, y])
#     if x < 0 and y < 0:
#         clA[1].append([x, y])
# clB = [[], [], [], [], []]
# for s in open('files/27B-2.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y < 45 and x < 0 and x > - 25:
#         clB[0].append([x, y])
#     elif y > 0 and y < 15 and x > 0 and x < 35:
#         clB[1].append([x, y])
#     elif x < -25 and y < -25:
#         clB[2].append([x, y])
#     elif y < -20 and y > - 40 and x < 25:
#         clB[3].append([x, y])
#     elif x > 0 and x < 20 and y < 0 and y > -20:
#         clB[4].append([x, y])
# from math import dist
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# cenA = [centr(cl) for cl in clA]
# cenB = [centr(cl) for cl in clB]
# pxa = sum(x for x,y in cenA) / len(cenA)
# pya = sum(y for x,y in cenA) / len(cenA)
# pxb = sum(x for x,y in cenB) / len(cenB)
# pyb = sum(y for x,y in cenB) / len(cenB)
# print(abs(int(pxa*1000)), abs(int(pya*1000)))
# print(abs(int(pxb*1000)), abs(int(pyb*1000)))



# clA = [[], []]
# for s in open('files/27A.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y < 0:
#         clA[0].append([x, y])
#     if y > 0:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27B.txt'):
#     x, y = [float(d) for d in s.split()]
#     if x > 18:
#         clB[0].append([x, y])
#     if x > 0 and x < 8:
#         clB[1].append([x, y])
#     if y < - 30:
#         clB[2].append([x, y])
# from math import *
# def center(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# cenA = [center(cl) for cl in clA]
# cenB = [center(cl) for cl in clB]
# px = sum(x for x, y in cenA)
# py = sum(y for x, y in cenA)
# print(int(px)*10000, int(py)*10000)
# sx = sum(x for x, y in cenB)
# sy = sum(y for x, y in cenB)
# print(int(sx)*10000, int(sy)*10000)




# clA = [[], []]
# for s in open('files/27AA.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y < 0:
#         clA[0].append([x, y])
#     if y > 0:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27BB.txt'):
#     x, y = [float(d) for d in s.split()]
#     if x > 18:
#         clB[0].append([x, y])
#     if y < - 28:
#         clB[1].append([x, y])
#     if x > 0 and x < 8:
#         clB[2].append([x, y])
# from math import *
# def center(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# cenA = [center(cl) for cl in clA]
# cenB = [center(cl) for cl in clB]
# asx = sum(x for x,y in cenA)
# asy = sum(y for x, y in cenA)
# print(int(abs(asx)*10000), int(abs(asy)*10000))
# bsx = sum(x for x, y in cenB)
# bsy = sum(y for x, y in cenB)
# print(int(abs(bsx)*10000), int(abs(bsy)*10000))


# clA = [[], []]
# for s in open('fileA'):
#     x, y = [float(d) for d in s.split()]
#     if y > 10:
#         clA[0].append([x, y])
#     else:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('fileB.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y > 10:
#         clB[0].append([x, y])
#     if y < 10:
#         clB[1].append([x, y])
#     if x < 0:
#         clB[2].append([x, y])
# from math import dist
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# cenA = [centr(cl) for cl in clA]
# px = min(x for x,y in cenA)#мин из абсцисс центров кластеов
# py = min(y for x, y in cenA)#мин из ординат центров кластеов
# print(int(px*10000), int(py*10000))



# clA = [[], []]
# for s in open('files/27var02A.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y < 15 and x < 15:
#         clA[0].append((x, y))
#     if y < 25 and y > 15 and x < 15:
#         clA[1].append((x, y))
# clB = [[], [], []]
# for s in open('files/27var02B.txt'):
#     x, y = [float(d) for d in s.split()]
#     if y > 5 and x < 0 and x > -1.5:
#         clB[0].append((x, y))
#     if y < 5 and x > -1:
#         clB[1].append((x, y))
#     if y < 5 and x < -1 and x > -2:
#         clB[2].append((x, y))
# from math import *
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# cl1 = centr(clA[0])
# cl2 = centr(clA[1])
# ras1 = [dist(cl1, p) for p in clA[1]]
# ras2 = [dist(cl2, p) for p in clA[0]]
# p1, p2 = min(ras1+ras2), max(ras1 + ras2)
# print(p1*10000//1, p2*10000//1)
# #print([len(cl) for cl in clB])
# c1 = centr(clB[0])
# c2 = centr(clB[2])
# q1 = sum(dist(c1, p) for p in clB[0] if p != cl1)/(len(clB[0])-1)
# q2 = sum(dist(c1, p) for p in clB[2] if p != cl2)/(len(clB[2])-1)
# print(q1*10000//1, q2*10000//1)



# clA = [[], []]
# for s in open('files/27var11A.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if x < 0 and x > -5 and y > -30:
#         clA[0].append([x, y])
#     if x > 0 and x < 5 and y > -30:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27var11B.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if x > 25 and x < 35:
#         clB[0].append([x, y])
#     if y < 16 and y > 10 and x > 0 and x < 20:
#         clB[1].append([x, y])
#     if y > 16 and y < 24 and x > 0 and x < 25:
#         clB[2].append([x, y])
# from math import *
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# c1a = centr(clA[0])
# c2a = centr(clA[1])
# p1 = dist(c1a, c2a)
# ras1 = max([dist(c1a, cl) for cl in clA[0]])
# ras2 = max([dist(c2a, cl) for cl in clA[1]])
# p2 = max(ras1, ras2)
# print(int(p1*10000), int(p2*10000))
# q1 = min([len(cl) for cl in clB])
# q2 = max([len(cl) for cl in clB])
# print(int(q1), int(q2))


# clA = [[], []]
# for s in open('files/27_A_23284.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if y > 15:
#         clA[0].append([x, y])
#     if y < 15:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27_B_23284.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if x > 20 and y < 40:
#         clB[0].append([x, y])
#     if y < 30 and y > 22 and x < 12:
#         clB[1].append([x, y])
#     if x < 20 and x > 12:
#         clB[2].append([x, y])
# from math import *
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# c1a = centr(clA[0])
# c2a = centr(clA[1])
# p1 = int(abs(c1a[0] + c2a[0])*10000)
# p2 = int(abs(c1a[1] + c2a[1])*10000)
# print(p1, p2)
# c1b = centr(clB[0])
# c2b = centr(clB[1])
# c3b = centr(clB[2])
# q1 = min([dist(c1b, c2b), dist(c1b, c3b), dist(c2b, c3b)])
# q2 = max([dist(c1b, c2b), dist(c1b, c3b), dist(c2b, c3b)])
# print(int(abs(q1*10000)), int(abs(q2*10000)))







# clA = [[], []]
# for s in open('files/27A_1_23429.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if x > -20:
#         clA[0].append([x, y])
#     if x < -20:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27B_1_23429.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if x > -10 and y < -20:
#         clB[0].append([x, y])
#     if x < -10 and x > -30 and y < -30:
#         clB[1].append([x, y])
#     if x < -30:
#         clB[2].append([x, y])
# from math import *
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# c1a = centr(clA[0])
# c2a = centr(clA[1])
# p1 = c1a[0] + c2a[0]
# p2 = c1a[1] + c2a[1]
# print(abs(int(p1*10000)), abs(int(p2*10000)))
# c1b = centr(clB[0])
# c2b = centr(clB[1])
# c3b = centr(clB[2])
# ras1 = dist(c1b, (0, 0))
# ras2 = dist(c2b, (0, 0))
# ras3 = dist(c3b, (0, 0))
# q1 = min(ras1, ras2, ras3)
# q2 = max(ras1, ras2, ras3)
# print(abs(int(q1*10000)), abs(int(q2*10000)))





# clA = [[], []]
# for s in open('files/27_A_25364.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if y > 8:
#         clA[0].append([x, y])
#     else:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27_B_25364.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if x > 20:
#         clB[0].append([x, y])
#     if y > 22:
#         clB[1].append([x, y])
#     if y < 22 and x < 20:
#         clB[2].append([x, y])
# from math import *
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# c1a = centr(clA[0])
# c2a = centr(clA[1])
# c1b = centr(clB[0])
# c2b = centr(clB[1])
# c3b = centr(clB[2])

# a1 = dist(c1a, (1, 1))
# a2 = dist(c2a, (1, 1))
# p1 = min(a1, a2)
# p2 = max(a1, a2)

# print(int(p1*10000), int(p2*10000))

# #print([len(cl) for cl in clB])

# a = [dist(c1b, p) for p in clB[0]]
# a1 = [x for x in a if x <= 1.2]
# a2 = [x for x in a if x <= 0.75]
# print(len(a1), len(a2))



# clA = [[], []]
# for s in open('files/27_A.txt'):
#     x, y =[float(d) for d in s.replace(',', '.').split()]
#     if y > 0:
#         clA[0].append([x, y])
#     if y < 0:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27_B.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if x > 1 and x < 9:
#         clB[0].append([x, y])
#     if y > 0 and x < -5 and x > -12:
#         clB[1].append([x, y])
#     if y < -7 and y > -17 and x > -15 and x < -7:
#         clB[2].append([x, y])
# from math import *
# def ras(c1, c2):
#     m = []
#     for p1 in c1:
#         for p2 in c2:
#             m.append([dist(p1, p2), p1, p2])
#     return max(m)
# ca = ras(clA[0], clA[1])
# ota1 = abs(ca[1][0] - ca[2][0])
# ota2 = ca[1][1] + ca[2][1]
# #print(int(ota1*1000), int(ota2*1000))
# c1b = ras(clB[0], clB[1])
# c2b = ras(clB[0], clB[2])
# c3b = ras(clB[1], clB[2])
# b11 = c1b[1]
# b12 = c1b[2]
# b21 = c2b[1]
# b22 = c2b[2]
# b31 = c3b[1]
# b32 = c3b[2]
# ald = c1b[0]+c2b[0]+c3b[0]
# #print(int(ald*100))
# ld11 = dist(b11, (1, 1))
# ld12 = dist(b12, (1, 1))
# ld21 = dist(b21, (1, 1))
# ld22 = dist(b22, (1, 1))
# ld31 = dist(b31, (1, 1))
# ld32 = dist(b32, (1, 1))
# q2 = max(ld11, ld12, ld21, ld22, ld31, ld32)
# print(int(q2*100))



# clA = [[], []]
# for s in open('files/27_A_27637.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if y > 15:
#         clA[0].append([x, y])
#     else:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27_B_27637.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if y > 23:
#         clB[0].append([x, y])
#     if y < 23 and x < 24:
#         clB[1].append([x, y])
#     if x > 24:
#         clB[2].append([x, y])
# from math import *
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# c1a = centr(clA[0])
# c2a = centr(clA[1])
# d1 = dist(c1a, (-1,1.3))
# d2 = dist(c2a, (-1, 1.3))
# a2 = (d1+d2)*10000
# #print(min([len(cl) for cl in clA]), int(a2))
# c1b = centr(clB[0])
# c2b = centr(clB[1])
# c3b = centr(clB[2])
# #print([len(cl) for cl in clB])
# # q = [dist(c2b, p) for p in clB[2] if p != c2b]
# # qq = [x for x in q if x <= 1.6]
# # print(len(qq))


# qqq = [dist(c1b, p) for p in clB[0]]
# b2 = max(qqq)*10000
# print(int(b2))


# A = [[], []]
# for s in open('files/27_A_28946.txt'):
#     x,y = [float(d) for d in s.replace(',', '.').split()]
#     if y > 15:
#         A[0].append([x, y])
#     else:
#         A[1].append([x, y])
# B = [[], [], []]
# for s in open('files/27_B_28946.txt'):
#     x,y = [float(d) for d in s.replace(',', '.').split()]
#     if y > 22:
#         B[0].append([x, y])
#     if y < 22 and x < 24:
#         B[1].append([x, y])
#     if x > 24:
#         B[2].append([x, y])
# from math import *
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# #print([len(cl) for cl in A]) #A[0]
# c1a = centr(A[0])
# a1 = [i for i in A[0] if i[1] < c1a[1]]
# #print(len(a1))
# c2a = centr(A[1])
# a2 = abs(c1a[0] - c2a[0])
# #print(int(a2*10000))
# #print([len(cl) for cl in B]) #B[2]

# c3b = centr(B[2])
# b1 = [i for i in B[2] if abs(c3b[0]-i[0]) <=0.9 and abs(c3b[1]-i[1]) <= 0.9]
# #print(len(b1))
# c1b = centr(B[0])
# c2b = centr(B[1])
# b2 = abs(c1b[1] - c2b[1])
# print(int(b2*10000))


A = [[],[],[]]
for s in open('files/27kab.txt'):
    x, y = [float(d) for d in s.replace(',', '.').split()]
    if x < 21:
        A[0].append([x, y])
    if x > 21 and x < 41:
        A[1].append([x, y])
    if x > 41:
        A[2].append([x, y])
#print([len(cl) for cl in A]) #A[0] - пасхалко, A[2] - min

from math import *
def centr(cl):
    m = []
    for p in cl:
        s = sum(dist(p, p1) for p1 in cl)
        m.append([s, p])
    return min(m)[1]
c1a = centr(A[0])
c2a = centr(A[1])
c3a = centr(A[2])

def findizgoy(cl):
    center = centr(cl)
    yadro = min(cl, key=lambda p: dist(p, center))
    izgoy = max(cl, key=lambda p: dist(p, yadro))
    return izgoy

vozduh0 = max(A[0], key=lambda x: x[1])
vozduh1 = max(A[1], key=lambda x: x[1])
vozduh2 = max(A[2], key=lambda x: x[1])

izgoy0 = findizgoy(A[0])
izgoy1 = findizgoy(A[1])
izgoy2 = findizgoy(A[2])
#print(izgoy0, izgoy1, izgoy2)

yadro0 = min(A[0], key=lambda p: dist(p, c1a))
yadro1 = min(A[1], key=lambda p: dist(p, c2a))
yadro2 = min(A[2], key=lambda p: dist(p, c3a))

A1 = dist(max(A[0], key=lambda x: x[1]), findizgoy(A[2]))
print(int(A1)*1000)

A2 = dist(yadro0, vozduh0) + dist(yadro1, vozduh1) + dist(yadro2, vozduh2)
print(int(A2)*1000)

A3 = dist(izgoy0, izgoy1) + dist(izgoy1, izgoy2) + dist(izgoy2, izgoy0)
print(int(A3)*1000)