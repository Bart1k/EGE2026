#про память и пользователей
# f = open('file')
# s, n = map(int ,f.readline().split())
# a = sorted([int(i) for i in f], reverse=True) #revers - переворачиваем список
# files = []
# for i in a:
#     if sum(files) + i <= s:
#         files.append(i)
# print(len(files), min(files))


#2)про грузовик и грузы
# f = open('file')
# n, m = map(int ,f.readline().split())
# a = sorted([int(i) for i in f])
# cargo = [i for i in a if 100 < i < 180]
# last = [i for i in a if not i in cargo]
# for i in last:
#     if sum(cargo) + i <= m:
#         cargo.append(i)
# t = m - sum(cargo[::-1])
# mx = max(i for i in last if i <= t)
# sm = sum(cargo[::-1]) + mx
# print(mx, sm)




#1)
# f = open('files/26_1232.txt')
# s, n  = [int(x) for x in f.readline().split()]
# a = [int(x) for x in f]
# a.sort()
# disk = []
# for i in range(len(a)):
#     disk.append(a[i])
#     if sum(disk) > s:
#         disk.pop(-1)
# disk.pop(-1)
# m = max(x for x in a if sum(disk)+x <= s)
# print(m)



# f = open('files/26_2149.txt')
# n, m = [int(x) for x in f.readline().split()]
# a = [int(x) for x in f]
# a.sort()
# pic = [x for x in a if x <= 100]
# pic.sort()
# vid = [x for x in a if x >= 101]
# vid.sort()
# disk = []
# for i in vid:
#     disk.append(i)
#     if sum(disk) >= m//2:
#         break
# for j in pic:
#     disk.append(j)
#     if sum(disk) > m:
#         disk.pop(-1)
#         break
# disk.pop(-1)
# for k in pic[::-1]:
#     disk.append(k)
#     if sum(disk) > m:
#         disk.pop(-1)
# print(m-sum(disk), len(disk))

# k = 0
# ans = []
# for s in open('files/09-36.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     am = [x for x in a if sum(a)//len(a) == x]
#     an = [x for x in a if int(x**0.5) == x**0.5]
#     if len(am) > 0 and len(an) > 0 and k % 2 == 0:
#         ans.append(k)
# print(sum(ans))



# f = open('files/26_1876.txt')
# n = f.readline()
# a = []
# for i in f:
#     rd, nm = [int(x) for x in i.split()]
#     a.append([-rd, nm])
# a.sort()
# norm = []
# for i in range(len(a)-1):
#     rd1, nm1 = a[i]
#     rd2, nm2 = a[i+1]
#     if rd1 == rd2 and nm2 - nm1 == 3:
#         norm.append((abs(rd1), nm1+1))
# result = max(norm, key=lambda x: (x[0], -x[1]))
# print(result)








# f = open('files/26_3664.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     r, m = [int(x) for x in i.split()]
#     a.append([r, m])
# a.sort()
# norm = []
# k = []
# for i in range(len(a) - 1):
#     r1, m1 = a[i]
#     r2, m2 = a[i+1]
#     if r1 == r2 and m2 - m1 > 0:
#         k.append(m2 - m1 - 1)
#     if m2 - m1 - 1 == 9743:
#         print(r1)
# #         norm.append(r1)
# # print(max(k))


# f = open('files/26_3023.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     s, m = [int(x) for x in i.split()]
#     a.append((s, m))
# a = set(a)
# a = sorted(a)
# norm = []
# k = 1
# for i in range(len(a)-1):
#     s1, m1 = a[i-1]
#     s2, m2 = a[i]
#     if s1 == s2 and m2 - m1 == 2:
#         k += 1
#         norm.append([k, -s1])
#     else:
#         k = 1
# print(max(norm))



# f = open('files/26_5228.txt')
# n = int(f.readline())
# a = [int(x) for x in f]
# a.sort(reverse=1)
# b = [a.pop(0)]
# for x in a:
#     if b[-1] - x >= 8:
#         b.append(x)
# print(len(b), min(b))



# f1 = open('files/26_681 (2).txt')
# f2 = open('files/26_681 (3).txt')
# n, k, m = [int(x) for x in f1.readline().split()]
# n1, k1, m1 = [int(x) for x in f2.readline().split()]
# al = [int(x) for x in f2]
# a = [int(x) for x in f1]
# a.sort()
# b = [x for x in a]
# b.sort(reverse=1)
# bd = []
# pl = []
# ost = []
# for i in range(k):
#     bd.append(a[i])
# #print(min(bd))
# for j in range(m):
#     pl.append(b[j])
# #print(min(pl))
# for r in range(n):
#     if al[r] not in bd and al[r] not in pl:
#         ost.append(al[r])
# #print(sum(ost)//len(ost))
# print(sum(bd)//len(bd))


# f = open('files/26_2612 (1).txt')
# n, m = [int(x) for x in f.readline().split()]
# a = [int(x) for x in f]
# a.sort(reverse=1)
# post = []
# ost = []
# for i in range(m):
#     post.append(a[i])
# #print(post)
# # print(post.count(274))
# # print(post.count(275))
# #print(post.count(276))
# # print(a.count(274))
# nepost = []
# for x in a:
#     if x < 274:
#         nepost.append(x)
# print(sum(nepost)//len(nepost))


# f = open('files/26_1275 (2).txt')
# s, n = [int(x) for x in f.readline().split()]
# a = [int(x) for x in f]
# a.sort()
# disk = []
# for i in a:
#     disk.append(i)
#     if sum(disk) > s:
#         disk.pop(-1)
# disk.pop(-1)
# for x in (a[::-1]):
#     disk.append(x)
#     if sum(disk) > s:
#         disk.pop(-1)
# print(sum(disk),(len(a) - len(disk)))


#неверно
# f = open('files/26_25363 (3).txt')
# n = int(f.readline())
# a = []
# k = 0
# for i in f:
#     oz, act = [int(x) for x in i.split()]
#     k += 1
#     a.append([oz, act, k])
# a.sort(key = lambda x: (x[1], x[2]))
# left = []
# right = []
# for item in a:
#     oz, act, num = item
#     if oz < act:
#         left.append(item)
#     else:
#         right.append(item)
# post = left + right[::-1]
# print(left[-1], right[0])



# f = open('files/26_8__1kubw.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     rw, mt = [int(x) for x in i.split()]
#     a.append([rw, mt])
# a.sort()
# gd = []
# for j in range(len(a) - 1):
#     rw1, mt1 = a[j]
#     rw2, mt2 = a[j+1]
#     if rw1 == rw2 and mt2 - mt1 == 3:
#         gd.append([rw1, mt1+1])
# print(min(gd))


# f = open('files/26_9__3ck7l.txt')
# k = int(f.readline())
# n = int(f.readline())
# a = []
# for i in f:
#     c, e = [int(x) for x in i.split()]
#     a.append([c, e])
# a.sort(key = lambda x: [x[0], -x[1]])
# cnt = t = 0
# cam = [[] for i in range(n)]
# for i in a:
#     for j in range(n):
#         if not cam[j] or i[0] > cam[j][-1][1]+5:
#             cam[j].append(i)
#             t += i[-1] - i[0]
#             cnt += 1
#             break
# for i in cam:
#     print(i)
# print(cnt, t)


# f = open('files/26_2M__3whpt.txt')
# n, k = [int(x) for x in f.readline().split()]
# st = []
# ed = []
# c = 0
# for i in f:
#     a, b = [int(x) for x in i.split()]
#     c += 1
#     if a < b:
#         st.append([a, c])
#     else:
#         ed.append([b, c])
# st.sort()
# ed.sort(reverse=1)
# g = st + ed
# print(len(st), g[k-1][1])



# f = open('files/1_26_conf__3uznj.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     c, e = [int(x) for x in i.split()]
#     a.append([c, e])
# a.sort(key = lambda x: [x[1], x[0]])
# conf = [a.pop(0)]
# for i in a:
#     if i[0] >= conf[-1][1]:
#         conf.append(i)
# #print(len(conf))
# po = []
# for i in a:
#     if i[0] >= 1273:
#         po.append(i[0])
# print(conf[-2], max(po), 1299-1273)
# #print(conf)


# f = open('files/26_9__3ck5k.txt')
# k = int(f.readline())
# n = int(f.readline())
# a = []
# for i in f:
#     c, e = [int(x) for x in i.split()]
#     a.append([c, e])
# a.sort(key = lambda x: [x[0], -x[1]])
# ans = [-1]*(n)
# m = 0
# nm = 0
# for i in a:
#     for j in range(len(ans)):
#         if i[0] > ans[j]:
#             m += 1
#             ans[j] = i[1]
#             if m == 100:
#                 nm = j + 1
#             break
# print(m, nm)



# f = open('files/26_25363 (3).txt')
# left = []
# right = []
# n = int(f.readline())
# k = 0
# for i in f:
#     x, y = [int(x) for x in i.split()]
#     k += 1
#     if x < y:
#         left.append([x, k])
#     else:
#         right.append([y, k])
# left.sort()
# right.sort(reverse=1)
# post = left + right
# print(left[-1], right[0], len(right) - 1)



# f = open('files/3_26_conf__3uznv.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     x, y = [int(j) for j in i.split()]
#     a.append([x, y])
# a.sort(key = lambda x: x[1])
# zl = [a.pop(0)]
# for i in a:
#     if i[0] >= zl[-1][1]:
#         zl.append(i)
# #print(len(zl))
# ost = []
# for i in a:
#     if i[0] >= 1288:
#         ost.append(i)
# ost.sort()
# print(ost[0])


# f = open('files/4_26_conf__3uzok.txt')
# a, b = [int(x) for x in f.readline().split()]

# plane = []
# for i in f:
#     st, ed = [int(j) for j in i.split()]
#     plane.append([st, ed])
# plane.sort(key = lambda x: (x[1], x[0]))
# #print(len(plane))

# plane = [flight for flight in plane if flight[1] <= a]
# #print(len(plane))
# race = [plane.pop(0)]
# for i in plane:
#     if i[0] >= race[-1][1]:
#         race.append(i)
# #print(len(race)) #1
# #print(race[-2])
# print(race[-1])
# for i in plane:
#     if i[0] >= 7944:
#         print(i)


# f = open('files/26_1M__3whph.txt')
# n = int(f.readline())
# start = []
# end = []
# k = 0
# for i in f:
#     sh, ok = [int(x) for x in i.split()]
#     k += 1
#     if sh < ok:
#         start.append([sh, k])
#     else:
#         end.append([ok, k])
# start.sort()
# end.sort(reverse=1)
# print(start[-2], start[-1], end[1], end[2])




# f = open('files/26_4M__63amv.txt')
# n = int(f.readline())
# start = []
# end = []
# k = 0
# for i in f:
#     sh, ok = [int(x) for x in i.split()]
#     k += 1
#     if sh < ok and k % 5 != 0:
#         start.append([sh, k])
#     if ok < sh and k % 5 != 0:
#         end.append([ok, k])
#     if sh > ok and k % 5 == 0:
#         start.append([sh, k])
#     if ok > sh and k % 5 == 0:
#         end.append([ok, k])
# start.sort()
# end.sort(reverse=1)
# #print(end[0])
# race = start + end
# print(len(start) - len(race)//2)




# f = open('files/26-2__2yr4z.txt')
# k, n = [int(x) for x in f.readline().split()]
# cam = [[] for i in range(k)]
# a = []
# for i in f:
#     nac, kon = [int(x) for x in i.split()]
#     a.append([nac, kon])
# a.sort()
# c = mx = 0
# for i in a:
#     for j in range(k):
#         if (not cam[j]) or (i[0] > cam[j][-1][1]):
#             cam[j].append(i)
#             c += 1
#             mx = max(mx, i[0])
#             break
#         if i[0] == 1439:
#             print(j)
# #print(c)
# print(mx)



# f = open('files/26__1ux52.txt')
# n = int(f.readline())
# a = []
# park = [[] for i in range(100)]
# for i in f:
#     t = i.split()
#     a.append([int(t[0]), int(t[0]) + int(t[1]), t[2]])
# a.sort()
# c1 = c2 = 0
# for i in a:
#     if i[2] == 'A':
#         for j in range(100):
#             if (not park[j]) or (i[0] >= park[j][-1][1]):
#                 park[j].append(i)
#                 c1 += 1
#                 break
#     else:
#         for j in range(80, 100):
#             if (not park[j]) or (i[0] >= park[j][-1][1]):
#                 park[j].append(i)
#                 c2 += 1
#                 break
# #for i in range(100):
#     #print(i+1, park[i])
# print(c1, n - c1 - c2)


# f = open('files/Задание_26__lood__rjlq.txt')
# n = int(f.readline())
# mon = []
# for i in f:
#     x, y = [int(j) for j in i.split()]
#     mon.append([x, y])
# mon.sort()

# max_len = 0
# best_row = 0
# current_len = 1

# for i in range(len(mon) - 1):
#     r1, m1 = mon[i]
#     r2, m2 = mon[i+1]
    
#     if r1 == r2:  # один ряд
#         if m2 == m1 + 1:  # идут подряд
#             current_len += 1
#         else:
#             # прервалась непрерывная последовательность
#             if current_len > max_len:
#                 max_len = current_len
#                 best_row = r1
#             current_len = 1
#     else:  # перешли в другой ряд
#         # проверяем последнюю группу в предыдущем ряду
#         if current_len > max_len:
#             max_len = current_len
#             best_row = r1
#         current_len = 1

# # проверка последней группы
# if current_len > max_len:
#     max_len = current_len
#     best_row = mon[-1][0]

# print(max_len, best_row)




# f = open('files/26_23283.txt')
# k = int(f.readline()) #кол-во окон
# n = int(f.readline()) #кол-во людей
# a = []
# for i in f:
#     x, y = [int(j) for j in i.split()]
#     a.append([x, y])
# a.sort()
# okna = [[] for i in range(k)]
# c = mx = 0
# for i in a:
#     for j in range(1, k):
#         if (not okna[j]) or i[0] > okna[j][-1][1]:
#             okna[j].append(i)
#             c += 1
#             mx = max(mx, i[0])
#             break
#         #if i[0] == 1437:
#             #print(j+1)
# #print(c) #793
# #print(mx)
# # for i in range(1, k):
# #     print(i, okna[i])


# f = open('files/26_23208.txt')
# n = int(f.readline())
# st = []
# ed = []
# k = 0
# for i in f:
#     x, y = [int(j) for j in i.split()] #x - sh   y - okr
#     k += 1
#     if x < y:
#         st.append([x, k])
#     else:
#         ed.append([y, k])
# st.sort()
# ed.sort(reverse=1)
# #print(st[-1], ed[0]) #503
# #print(len(st)) #478


# f = open('files/26_21910.txt')
# n = int(f.readline())
# a = [int(x) for x in f]
# a.sort(reverse=1)
# b = [a.pop(0)]
# for i in a:
#     if b[-1] - i >= 9:
#         b.append(i)
# #print(len(b)) # 1040
# #print(b[-1]) # 57


# f = open('files/26_21719.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     x, y = [int(j) for j in i.split()]
#     a.append((x, y))
# a.sort()
# a = list(set(a))  
# a.sort()
# k = mx = 1
# for i in range(len(a) - 1):
#     if a[i][0] == a[i+1][0] and a[i+1][1] - a[i][1] == 2:
#         k += 1
#         mx = max(mx, k)
#     else:
#         k = 1
#     if mx == 42:
#         print(a[i][0]) #10135
#         break
# #print(mx) 42



#зал, где перед ними будет пусто
# f = open('files/26_20910 (1).txt')
# n, m, k = [int(x) for x in f.readline().split()]
# min_ryad = [m+1]*(k+1)
# for s in f:
#     ryad, mesto = [int(x) for x in s.split()]
#     min_ryad[mesto] = min(min_ryad[mesto], ryad)
# m = []
# for mesto in range(1, k):
#     r = min(min_ryad[mesto], min_ryad[mesto+1]) - 1
#     if r == 21028:
#         print(mesto, mesto+1)
#     m.append(r)
# print(max(m))


# f = open('files/26_27779.txt')
# n = int(f.readline())
# a = [int(x) for x in f]
# a.sort(reverse=1)
# tort = [a.pop(0)]
# for i in a:
#     if tort[-1] - i >= 8:
#         tort.append(i)
# #print(len(tort))
# print(tort[-1])
# tort.pop(-1)
# for i in a:
#     if tort[-1] - i >= 8:
#         tort.append(i)
#         break
# print(tort[-1]) 

# f = open('files/26_27636 (1).txt')
# s, n = [int(x) for x in f.readline().split()]
# print(s)
# a = [int(x) for x in f]
# a.sort()
# kor = []
# for i in a:
#     kor.append(i)
#     if sum(kor) > s:
#         kor.pop(-1)
#         break
# #print(len(a) - len(kor))
# s1 = sum(a) - sum(kor)
# print(sum(kor))
# print(s1)



# f = open('files/26_27636 (1).txt')
# s, n = [int(x) for x in f.readline().split()]

# a = sorted([int(x) for x in f])
# ship = []
# for i in a:
#     ship.append(i)
#     if sum(ship) > s:
#         ship.pop(-1)
#         break
# print(len(a) - len(ship), sum(a) - sum(ship))

# f = open('files/26_25363 (3).txt')
# n = int(f.readline())
# k = 0
# st = []
# end = []
# a = []
# for i in f:
#     oz, ac = [int(x) for x in i.split()]
#     k += 1
#     if oz < ac:
#         st.append((oz, k))
#     else:
#         end.append((ac, k))
# st.sort()
# end.sort(reverse=1)
# #print(st[-1], end[0])
# print(len(end) - 1)

# f = open('files/26_23383.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     id, tc = [int(x) for x in i.split()]
#     a.append((tc, id))
# a = sorted(set(a))
# a.sort(key=lambda x: (x[0], x[1]))
# k = 1
# m = []
# for i in range(len(a) - 1):
#     tc1, ed1 = a[i]
#     tc2, ed2 = a[i+1]
#     if tc1 == tc2 and ed2 - ed1 == 1:
#         k += 1
#         m.append(k)
#     else:
#         k = 1
#     if k == 56:
#         print(tc1)
# print(max(m))   


# f = open('files/26_1__1vn98.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     x, y, z = i.split()
#     if z == 'A':
#         a.append((int(x), int(x) + int(y), 0))
#     else:
#         a.append((int(x), int(x) + int(y), 180))
# a.sort()
# otv = [[] for i in range(200)]
# c = 0
# k = 0
# for i in a:
#     for j in range(i[2], 200):
#         if (not otv[j]) or (i[0] >= otv[j][-1][1]):
#             otv[j].append(i)
#             if i[2] == 180:
#                 c += 1
#             k += 1
#             break
# # for i in range(len(otv)):
# #     print(i+1, otv[i])
# #print(c, n - k)


#ВЕРНУТЬСЯ
# f = open('files/26_7__1vn9f.txt')
# n = int(f.readline())
# k = int(f.readline())
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append((st, ed))
# a.sort()
# zal = [[] for i in range(k)]
# c = mx = 0
# for i in a:
#     flag = 0
#     for j in range(len(zal)):
#         if (not zal[j]) or (i[0] > zal[j][-1][1] + 10):
#             zal[j].append(i)
#             c += 1
#             mx = max(mx, i[0])
#             flag = 1
#             break
#     if flag == 0:
#         wt = i[0] + 20
#         if wt + (i[1]-i[0]) <= 1440:
#             for j in range(len(zal)):
#                 if not zal[j] or wt > zal[j][-1][1] + 10 :
#                     ncl = (wt, i[1])  
#                     zal[j].append(ncl)
#                     c += 1
#                     mx = max(mx, i[0])
#                     flag = 1
#                     break
# #for i in range(len(zal)):
#     #print(i+1, zal[i])
# print(c, mx)   



# f = open('files/26_13__1vn9l.txt')
# k = int(f.readline())
# n = int(f.readline())
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append((st, ed))
# a.sort()
# cam = [[] for i in range(k)]
# c = mx = 0
# for i in a:
#     for j in range(len(cam)):
#         if (not cam[j]) or (i[0] > cam[j][-1][1] + 5):
#             cam[j].append(i)
#             c += 1
#             mx = max(mx, i[0])
#             if i[0] == 999:
#                 print(j+1)
#             break
# print(c, mx)


# f = open('files/6_26_conf__3uzor.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append((st, ed))
# a.sort(key = lambda x: x[1])
# c = 0
# zal = [a.pop(0)]
# for i in a:
#     if (i[0] >= zal[-1][1]):
#         zal.append(i)
#         c += (i[1]-i[0])
# print(len(zal), c)



# f = open('files/26_28945.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append((st, st+ed))
# a.sort(key = lambda x: x[1])
# road = [a.pop(0)]
# for i in a:
#     if i[0] > road[-1][1]:
#         road.append(i)
# #print(len(road)) #77
# #print(road[-2], road[-1])
# # for i in a:
# #     if i[0] > 9531:
# #         print(i)
#print(10000-9816)#184


# f = open('files/26_23570.txt')
# n, k = [int(x) for x in f.readline().split()]
# uch = [int(f.readline()) for i in range(n)]
# sneg = [10**20]*1001
# for i in range(k):
#     m, p = [int(x) for x in f.readline().split()]
#     sneg[m] = min(sneg[m], p)
# sneg = [[i, sneg[i]] for i in range(1, 1001)]
# sneg.sort(key = lambda x: [x[1], x[0]])
# mp = []
# mm = []
# for x in uch:
#     for m, p in sneg:
#         if m >= x:
#             mm.append(m)
#             mp.append(p)
#             break
# print(sum(mp), max(mm))


# f = open('files/26_23383.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     nm, tc = [int(x) for x in i.split()]
#     a.append((nm, tc))
# a = sorted(set(a))
# a.sort(key = lambda x: (x[1], x[0]))
# mx = []
# k = 1
# for i in range(len(a)-1):
#     nm1, tc1 = a[i]
#     nm2, tc2 = a[i+1]
#     if tc1 == tc2 and nm2 - nm1 == 1:
#         k += 1
#         mx.append(k)
#     else:
#         k = 1
#     if k == 56:
#         print(tc1)
# #print(max(mx))


# f = open('files/26_23283.txt')
# k = int(f.readline())
# n = int(f.readline())
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append((st, ed))
# a.sort()
# mfc = [[] for i in range(k)]
# k = mx = 0
# for i in a:
#     for j in range(len(mfc)):
#         if (not mfc[j]) or (i[0] > mfc[j][-1][1]):
#             mfc[j].append(i)
#             k += 1
#             mx = max(i[0], mx)
#             if mx == 1437:
#                 print(j+1)
#             break

# #for i in range(len(mfc)):
#     #print(i+1, mfc[i])
# #print(k, mx)


# f = open('files/26_1868 (1) (1).txt')
# n = int(f.readline())
# a = []
# for i in f:
#     rd, m = [int(x) for x in i.split()]
#     a.append((rd, m))
# a.sort()
# gd = []
# for i in range(len(a) - 1):
#     rd1, m1 = a[i]
#     rd2, m2 = a[i+1]
#     if rd1 == rd2 and m2 - m1 == 3:
#         gd.append((a[i], rd1))
# print(gd)


f = open('files/26_4629.txt')
n = int(f.readline())
a = [int(x) for x in f]
#a.sort()
#kassa
# des = a[:2500]
# dor = a[2500:]

# skidka = []
# for i in des:
#     skidka.append(i//2)
# print(sum(skidka)+sum(dor))


#chel
# a.sort(reverse=1)
# dor = a[:2500]
# des = a[2500:]
# skidka = []
# for i in dor:
#     skidka.append(i//2)
# print(sum(skidka)+sum(des))


# f = open('files/26_9756.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append((st, ed))
# a.sort(key = lambda x: x[1])
# a1 = [j for j in a if j[0] >= 991]
# print(a1)
# zal = [a.pop(0)]
# mx = 0
# for i in a:
#     if i[0] >= zal[-1][1]:
#         zal.append(i)
#         mx = max(mx, i[0])
# #print(len(zal), mx)
# #print(zal[-2])


# f = open('files/26_9847.txt')
# n = int(f.readline())
# a = [0]*1441
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     for i in range(st, ed):
#         a[i] += 1
# #print(max(a))
# for i in range(len(a)):
#     if a[i] == 643:
#         print(a[i], i)


# f = open('files/26_17565.txt')
# n, s = [int(x) for x in f.readline().split()]
# a = []
# for i in f:
#     idd, t1, t2, t3, sb = [int(x) for x in i.split()]
#     a.append((idd, t1+t2+t3, sb))
# a.sort(key = lambda x: [-x[1], -x[2], x[0]])
# #print(a[475]) #155 - проходной балл 154 - полупроходной
# pp = [x for x in a if x[1] == 154]
# print(len(pp))


# f = open('files/26_17643.txt')
# n = int(f.readline())
# a = []
# sm = 0
# for i in f:
#     ar, sale, st = [int(x) for x in i.split()] #0 - продан 1 - нет
#     sm += sale
#     a.append((ar, sale, st))
# #dop = [x for x in a if x[2] == 1 and x[0] == 51786]
# #print(len(dop))
# avg = sm/n
# dor = [x for x in a if x[1] > avg]
# des = [x for x in a if x[1] < avg]
# lp = [x for x in dor if x[2] == 0]
# lp.sort(key = lambda x: [x[0], -x[1]])
# kcnt = []
# k = 0
# for i in range(len(lp) - 1):
#     ar1, sale1, st1 = lp[i]
#     ar2, sale2, st2 = lp[i+1]
#     if ar1 == ar2:
#         k += 1
#         kcnt.append(k)
#         #if k == 50:
#             #print(lp[i]) #51786 (46481 - лидер)
#     else:
#         k = 0
# print(max(kcnt))
# vr = [x[1] for x in lp if x[0] == 46481]
# #print(sum(vr))


# f = open('files/26_23283.txt')
# k = int(f.readline())
# n = int(f.readline())
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append((st, ed))
# a.sort()
# okna = [[] for i in range(k)]
# k = mx = 0
# for i in a:
#     for j in range(len(okna)):
#         if (not okna[j]) or (i[0] > okna[j][-1][1]):
#             okna[j].append(i)
#             k += 1
#             mx = max(mx, i[0])
#             if mx == 1437:
#                 print(j+1)
#             break
# #print(mx)
# #print(k)
# #for i in range(len(okna)):
#     #print(i+1, okna[i])



# f = open('files/26_23383.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     idd, tc = [int(x) for x in i.split()]
#     a.append((idd, tc))
# a = sorted(set(a))
# a.sort(key = lambda x: (x[1], x[0]))
# k = 1
# kcnt = []
# for i in range(len(a) - 1):
#     idd1, tc1 = a[i]
#     idd2, tc2 = a[i+1]
#     if tc1 == tc2 and idd2 - idd1 == 1:
#         k += 1
#         kcnt.append(k)
#     else:
#         k = 1
#     if k == 56:
#         print(tc1)
# #print(max(kcnt)) # 56


# f = open('files/26 (3)_23427.txt')
# n, s, d = [int(x) for x in f.readline().split()]
# a = [int(x) for x in f]
# a.sort()
# mt = [s]
# for i in a:
#     if i - mt[-1] > d + len(mt) - 1:
#         mt.append(i)
# print(len(mt))
# print(mt[-1])
# #print(mt) 101 9881


# f = open('files/26_1.txt')
# n = int(f.readline())
# k = int(f.readline())
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append((st, ed,(ed-st)*k))
# a.sort(key = lambda x: x[1])
# zal = [a.pop(0)]
# for i in a:
#     if i[0] >= zal[-1][1]:
#         zal.append(i)
# #print(zal[-2])
# for i in a:
#     if i[0] >= 1259:
#         print(i)
# #print(len(zal))



# f = open('files/26_17643.txt')
# n = int(f.readline())
# a = []
# sm = 0
# for i in f:
#     ar, sale, st = [int(x) for x in i.split()]
#     sm += sale
#     a.append((ar, sale, st))
# avg = sm/n
# dor = [x for x in a if x[1] > avg]
# des = [x for x in a if x[1] < avg]
# cond = [x for x in dor if x[2] == 0]
# cond.sort(key = lambda x: [x[0], -x[1]])
# k = 1
# kc = []
# for i in range(len(cond) - 1):
#     ar1, sale1, st1 = cond[i]
#     ar2, sale2, st2 = cond[i+1]
#     if ar1 == ar2:
#         k += 1
#         kc.append(k)
#     else:
#         k = 1
#     #if k == 51:
#         #print(ar1, sale1, st1) #46481 51786
# #print(max(kc))
# lead = [x for x in a if x[0] == 51786 and x[2] == 1] #46481 - лидер
# #print(len(lead))
# sm1 = [x[1] for x in cond if x[0] == 46481]
# #print(sum(sm1))
# co = [x for x in a if x[0] == 46481 and x[2] == 1]
# print(len(co))


# f = open('files/26_13101.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     st, d, t = [int(x) for x in i.split()]
#     a.append((st, d, t))
# a.sort()
# q = [[], []] #окна

# k1 = k2 = 0
# for st, d, t in a:
#     #все кто закончили обслуживание до прихода нового клиента ушли
#     q[0] = [x for x in q[0] if x > st]
#     q[1] = [x for x in q[1] if x > st]
#     if t == 1 or (t == 0 and len(q[0]) <= len(q[1])):
#         if len(q[0]) >= 14:
#             k2 += 1
#             continue
#         if len(q[0]) == 0:
#             q[0] += [st+d]
#         else:
#             q[0] += [max(q[0]) + d]
#     else:
#         if len(q[1]) >= 14:
#             k2 += 1
#             continue
#         k1 += 1
#         if len(q[1]) == 0:
#             q[1] += [st+d]
#         else:
#             q[1] += [max(q[1]) + d]

# print(k1, k2)

# f = open('files/Задание_26__mixo__t7qt.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     r, m = [int(x) for x in i.split()]
#     a.append((r, m))
# a.sort()
# gd = []
# for i in range(len(a) - 1):
#     r1, m1 = a[i]
#     r2, m2 = a[i+1]
#     if r1 == r2 and m2 - m1 == 5:
#         gd.append((r1, m1, r2, m2))
# for i in gd:
#     print(i)


# f = open('files/Задание_26__o4nj__rs6l.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     r, m = [int(x) for x in i.split()]
#     a.append((r, m))
# a.sort(reverse=1)
# gd = []
# for i in range(len(a) - 1):
#     r1, m1 = a[i]
#     r2, m2 = a[i+1]
#     if r1 == r2 and m1 - m2 == 8:
#         gd.append((r1, m1, r2, m2))
# print(gd)


# f = open('files/task26__5z1ta.txt')
# n, m, k = [int(x) for x in f.readline().split()]
# a = []
# for i in f:
#     r, zm = [int(x) for x in i.split()] #ряд и занятое место
#     a.append([r, zm])
# hall = [[0] for i in range(k+1)]
# for r, zm in a:
#     hall[zm].append(r)
# for i in range(k+1):
#     if hall[i]:
#         hall[i].sort(reverse=1)

# mn1 = 1029310293091230
# for i in range(k-1):
#     p1 = hall[i][0] + 1
#     p2 = hall[i+1][0] + 1
#     if max(p1, p2) < mn1:
#         mn1 = max(p1, p2)
#         mn2 = i
# print(mn1, mn2)



# f = open("files/26__86lva.txt")

# # Считываем основные параметры зала:
# # n - количество занятых мест
# # m - количество рядов в зале
# # k - количество мест в каждом ряду
# n, m, k = map(int, f.readline().split())

# # Создаем структуру данных для хранения информации о занятых местах
# # a - список из k элементов (по количеству мест в ряду)
# # Каждый элемент a[i] представляет собой список, изначально содержащий [0, m+1]
# # 0 - виртуальный ряд перед первым рядом
# # m+1 - виртуальный ряд после последнего ряда
# a = [[0, m + 1] for i in range(k)]

# # Читаем информацию о каждом занятом месте из файла
# for i in f:
#     # Считываем координаты занятого места
#     # x - номер ряда, y - номер места
#     x, y = map(int, i.split())
#     # Добавляем номер ряда x в список для места y-1 (индексация с нуля)
#     a[y-1].append(x)

# # Создаем оптимизированную структуру данных b путем фильтрации массива a
# # Удаляем избыточную информацию о занятых местах, оставляя только
# # два ближайших к сцене занятых места для каждого номера места
# b = []
# for i in range(k):
#     # Сортируем список занятых рядов для текущего места по возрастанию
#     b.append(sorted(a[i]))
#     # Если в списке 4 или более элементов, удаляем два средних
#     # Оставляем только два ближайших к сцене занятых места
#     if len(b[i]) >= 4:
#         b[i].pop(2)  # Удаляем третий элемент (третий ближайший занятый ряд)
#         b[i].pop(1)  # Удаляем второй элемент (второй ближайший занятый ряд)
#     # Если в списке 3 элемента, удаляем средний
#     elif len(b[i]) == 3:
#         b[i].pop(1)  # Удаляем второй элемент (второй ближайший занятый ряд)

# # Инициализируем переменные для поиска оптимального решения
# mx = 0 # mx - максимальный номер ряда, удовлетворяющий условиям
                                                                                                  
                                                                                                  
# mx_i = 0 # mx_i - номер первого места в найденной паре (индекс с нуля)

# # Перебираем все возможные пары соседних мест
# for i in range(k - 1):
#     # Для текущей пары мест (i и i+1) получаем отсортированные списки
#     # занятых рядов из оптимизированной структуры b
#     t1 = sorted(b[i])   # Для места i
#     t2 = sorted(b[i + 1]) # Для места i+1

#     # Вычисляем количество свободных мест ПЕРЕД текущим занятым местом
#     # spot1 = (первый занятый ряд) - (виртуальный ряд 0) - 1
#     # Это дает количество свободных рядов от начала зала до первого занятого места
#     spot1 = t1[1] - t1[0] - 1

#     # Аналогично для соседнего места
#     spot2 = t2[1] - t2[0] - 1

#     # Выбираем минимальное значение из spot1 и spot2
#     # Это гарантирует, что для обоих мест в паре выполняется условие
#     # "перед выбранной парой занято не более двух кресел"
#     row = min(spot1, spot2)

#     # Проверяем, не заняты ли найденные места в исходных данных
#     # Возможна ситуация, когда при фильтрации мы удалили некоторые занятые места,
#     # поэтому нужно убедиться, что выбранный ряд действительно свободен
#     while row in a[i] or row in a[i + 1]:
#         # Если место занято, уменьшаем номер ряда
#         row -= 1

#     # Сравниваем найденный ряд с текущим максимальным
#     if row >= mx:
#         # Если найден ряд с большим или равным номером, обновляем максимум
#         mx = row # Сохраняем новый максимальный номер ряда
#         mx_i = i # Сохраняем индекс пары мест

# # Выводим результат: номер ряда mx и номер места mx_i+2
# # mx_i+2 потому что: индексация мест с нуля, а нам нужен номер второго места в паре
# # Например, если mx_i=0, то это пара мест 1-2, и мы выводим номер 2
# print(mx, mx_i + 2)



# f = open('files/26-150.txt')
# n, m, k = [int(x) for x in f.readline().split()]
# min_ryad = {z : m+1 for z in range(k)}

# for s in f:
#     r, z = [int(x) for x in s.split()]
#     min_ryad[z] = min(min_ryad[z], r)

# ot = []
# for i in range(k-1):
#     x = min_ryad[i]
#     y = min_ryad[i+1]
#     z = min(x-1, y-1)
#     ot.append(min(x-1, y-1))
#     if z == 9991:
#         print(i+1)
# #print(max(ot))



# f = open('files/26_23570.txt')
# n, k = [int(x) for x in f.readline().split()]
# uch = [int(f.readline()) for i in range(n)]
# uch.sort()
# sneg = []
# for i in f:
#     p, s = [int(x) for x in i.split()]
#     sneg.append([p, s])
# sneg.sort()
# sneg2 = [sneg[0]]
# for i in range(len(sneg) - 1):
#     if sneg[i][0] < sneg[i+1][0]:
#         sneg2.append(sneg[i+1])
# sneg2.sort(key = lambda x : [x[1], x[0]])
# sm = []
# mx = []
# for i in uch:
#     for x, y in sneg2:
#         if x >= i:
#             sm.append(y)
#             mx.append(x)
#             break
# print(sum(sm), max(mx))


# f = open('files/26_23283.tx')
# k = int(f.readline())
# n = int(f.readline())
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append((st, ed))
# a.sort()
# k = 0
# mfc = [[] for i in range(k)]
# for i in a:
#     for j in range(len(mfc)):
#         if (not mfc[j]) or (i[0] > mfc[j][-1][1]):
#             mfc[j].append(i)
#             k += 1
#             break
# print(k)



# f = open('files/26_13101.txt')
# n = int(f.readline())
# kl = []
# for i in f:
#     st, d, t = [int(x) for x in i.split()]
#     kl.append([st, d, t])
# kl.sort()
# ok1 = []
# ok2 = []
# k1 = k2 = 0
# for st, d, t in kl:
#     ok1 = [x for x in ok1 if x > st]
#     ok2 = [x for x in ok2 if x > st]
#     if t == 1 or (t == 0 and len(ok1) <= len(ok2)):
#         if len(ok1) == 0:
#             ok1.append(st+d)
#         elif len(ok1) < 14:
#             ok1.append(max(ok1) + d)
#         else:
#             k2 += 1
#     else:
#         if len(ok2) == 0:
#             ok2.append(st+d)
#             k1 += 1
#         elif len(ok2) < 14:
#             ok2.append(max(ok2) + d)
#             k1 += 1
#         else:
#             k2 += 1
# print(k1, k2)



# f = open('files/26_8432.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     st, ed, tp = i.split()
#     a.append((int(st), int(st)+int(ed), tp))
# a.sort()
# park = [[] for i in range(100)]
# k1 = k2 = k3 = 0
# for i in a:
#     if i[2] == 'A':
#         for j in range(len(park)):
#             if (not park[j]) or (i[0] >= park[j][-1][1]):
#                 park[j].append(i)
#                 k2 += 1
#                 break
#     else:
#             for j in range(70, 100):
#                 if (not park[j]) or (i[0] >= park[j][-1][1]):
#                     park[j].append(i)
#                     k1 += 1
#                     break
# k3 = n - k1 - k2
# print(k1, k3)


# f = open('files/banks.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     st, d, t = [int(x) for x in i.split()]
#     a.append((st, d, t))
# a.sort()
# ok1 = []
# ok2 = []
# k1 = k2 = 0
# for st, d, t in a:
#     ok1 = [x for x in ok1 if x > st]
#     ok2 = [x for x in ok2 if x > st]
#     if t == 1 or (t == 0 and len(ok1) <= len(ok2)):
#         if len(ok1) == 0:
#             ok1.append(st+d)
#         elif len(ok1) < 14:
#             ok1.append(max(ok1) + d)
#         else:
#             k2 += 1
#     else:
#         if len(ok2) == 0:
#             ok2.append(st+d)
#             k1 += 1
#         elif len(ok2) < 14:
#             ok2.append(max(ok2) + d)
#             k1 += 1
#         else:
#             k2 += 1
# print(k1, k2)


# f = open('files/26task__8k9oc.txt')
# n = int(f.readline())
# st = []
# ed = []
# k = 0
# for i in f:
#     oz, act = [int(x) for x in i.split()]
#     k += 1
#     if oz < act:
#         st.append([oz, k])
#     else:
#         ed.append([act, k])
# st.sort()
# ed.sort(reverse=1)
# #print(st[-1], ed[0])
# print(len(ed) - 1)


# f = open('files/26_15_23259.txt')
# n, m = [int(x) for x in f.readline().split()]
# data = [int(x) for x in f]

# ecip = data[:n]
# tel = data[n:]

# ecip.sort(reverse=1)
# tel.sort(reverse=1)

# a = []
# for size in tel:
#     for x in ecip:
#         if x <= size:
#             a.append(x)
#             ecip.remove(x)
#             break
# print(len(a), max(a))





# f = open('files/26-2__2yr4z.txt')

# k, n = [int(x) for x in f.readline().split()]
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append([st, ed])
# a.sort()
# c = mx = 0
# cells = [[] for i in range(k)]
# for i in a:
#     for j in range(k):
#         if (not cells[j]) or (i[0] > cells[j][-1][1]):
#             cells[j].append(i)
#             mx = max(mx, i[0])
#             c += 1
#             if mx == 1439:
#                 print(j+1)
#             break
# #print(c, mx)


# f = open('files/Задание_26__mixo__t7qt.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     r, m = [int(x) for x in i.split()]
#     a.append([r, m])
# a.sort()
# dosk = []
# for i in range(len(a)-1):
#     r1, m1 = a[i]
#     r2, m2 = a[i+1]
#     if r1 == r2 and m2 - m1 == 5:
#         dosk.append([r1, m2-1])
# print(dosk)



# f = open('files/26_9__3ck5k (2).txt')
# k = int(f.readline())
# n = int(f.readline())

# cam = [[] for i in range(n)]
# a = []
# for i in f:
#     st, ed= [int(x) for x in i.split()]
#     a.append([st, ed])
# a.sort(key = lambda x: [x[0], -x[1]])
# c = 0
# for i in a:
#     for j in range(n):
#         if (not cam[j]) or (i[0] > cam[j][-1][1]):
#             cam[j].append(i)
#             c += 1
#             if c == 100:
#                 print(j+1)
#             break
# print(c)



# f = open('files/26_6__4103i.txt')
# n = int(f.readline())
# day = [0]*1440
# for i in f:
#     x, y = i.split()
#     x = int(x)
#     y = int(y)
#     for j in range(x, y+1):
#         day[j] += 1
# mx = max(day)
# c = 0
# for i in day:
#     if i == mx:
#         c += 1
# print(c)

#ВАЖНО ПЕРЕРЕШАТЬ
# f = open('files/26_3__6wzob.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     st, ed, pr = [int(x) for x in i.split()]
#     a.append([st, ed, pr])
# a.sort(key = lambda x: x[1])

# price = [i[2] for i in a]
# tm = [i[1] - i[0] + 1 for i in a]

# for i in range(1, n):
#     for j in range(i):
#         if a[i][0] >= a[j][1] and a[i][2] + price[j] > price[i]:
#             price[i] = a[i][2] + price[j]
#             tm[i] = a[i][1] - a[i][0] + 1 + tm[j]
#         elif a[i][0] >= a[j][1] and a[i][2] + price[j] == price[i]:
#             if a[i][1] - a[i][0] + 1 + tm[j] < tm[i]:
#                 tm[i] = a[i][1] - a[i][0] + 1 + tm[j]
# mx = max(price) #629
# for i in range(n):
#     if price[i] == mx:
#         print(tm[i])



# f = open('files/26_19256 (1).txt')
# n = int(f.readline())

# a = []
# for i in f:
#     id, nm = [int(x) for x in i.split()]
#     a.append([id, nm])
# a.sort()
# k = 1
# ans = []
# for i in range(len(a) - 1):
#     id1, nm1 = a[i]
#     id2, nm2= a[i+1]
#     if id1 == id2 and nm2 - nm1 == 1:
#         k += 1
#         ans.append([k, id1])
#     else:
#         k = 1
# otv = []
# for i in ans:
#     if i[0] == 148:
#         otv.append(i)
# print(otv)



# f = open('files/26_2_23175.txt')
# n, m = [int(x) for x in f.readline().split()]

# mgr = [int(f.readline()) for i in range(n)]
# norm = [int(x) for x in f]

# mgr.sort(reverse=1)
# norm.sort(reverse=1)
# otv = []
# for i in mgr:
#     for j in norm:
#         if j>=i:
#             otv.append(i)
#             norm.remove(j)
#             break
# #print(len(otv))
# otv.sort(reverse=1)
# print(otv[0])


# f = open('files/26_6_23216.txt')
# k, m = [int(x) for x in f.readline().split()]
# n = int(f.readline())
# cam = [[] for i in range(k)]
# a = []
# for i in f:
#     st, ed = [int(x) for x in i.split()]
#     a.append([st, ed])
# a.sort()
# sm = mx = 0
# for i in a:
#     for j in range(k):
#         if (not cam[j]) or (i[0] > cam[j][-1][1]):
#             cam[j].append(i)
#             mx = max(mx, i[0])
#             sm += 1
#             if i[0] == 1389:
#                 print(j+1)
#             break
# #print(sm*m)
# #print(mx) #1389


# f = open('files/26vit2 (1)_23157.txt')
# a = []
# for i in f:
#     rm, st = [int(x) for x in i.split()]
#     a.append([rm, st])
# a.sort(reverse=1)
# cor = [a.pop(11)]
# for i in a:
#     if cor[-1][0] - i[0] >= 7 and cor[-1][1] != i[1]:
#         cor.append(i)
# #print(len(cor))
# print(cor[-1][0])


# f = open('files/26_15_23259.txt')
# n, m = [int(x) for x in f.readline().split()]
# massa = [int(f.readline()) for i in range(n)]
# norm = [int(x) for x in f]

# massa.sort(reverse=1)
# norm.sort(reverse=1)

# ans = []
# for i in massa:
#     for j in norm:
#         if j >= i:
#             ans.append(i)
#             norm.remove(j)
#             break
# print(len(ans), max(ans))


# f = open('files/26_17643.txt')
# n = int(f.readline())
# a = []
# sm = 0
# for i in f:
#     art, sale, st = [int(x) for x in i.split()]
#     a.append([art, sale, st])
#     sm += sale
# avg = sm / len(a)
# dor = [i for i in a if i[1] > 558.1075860688551]
# des = [i for i in a if i[1] < 558.1075860688551]

# cond = [x for x in dor if x[2] == 0]
# cond.sort()
# n46481 = [x for x in dor if x[0] == 46481 and x[2] == 1]
# n51786 = [x for x in dor if x[0] == 51786 and x[2] == 1]
# #print(len(n46481), len(n51786)) #46481 - кондидат
# k = 1
# ans = []
# for i in range(len(cond) - 1):
#     art1, sale1, st1 = cond[i]
#     art2, sale2, st2 = cond[i+1]
#     if art2 == art1:
#         k += 1
#         ans.append(k)
#         #if k == 51:
#             #print(cond[i]) #46481 or 51786
#     else:
#         k = 1
# #print(max(ans)) #51
# otv1 = 0
# for i in cond:
#     if i[0] == 46481 and i[2] == 0:
#         otv1 += i[1]
# #print(otv1)
# otv2 = 0
# for i in a:
#     if i[0] == 46481 and i[2] == 1:
#         otv2 += 1
# print(otv2)



# f = open('files/26_17687 (1).txt')

# n = int(f.readline())
# a = [int(x) for x in f]
# print(len(a)//9) #1103
# a.sort(reverse=1)
# dor = []
# ost = sum(a[1103:])
# print(ost)


# f = open('files/26_4629 (1).txt')
# n = int(f.readline())
# a = [int(x) for x in f]
# a.sort(reverse=1)
# ost1 = sum(a[2500:])
# ost2 = sum(a[:2500])/2
# print(ost1+ost2)


# f = open('files/26_28945.txt')
# n = int(f.readline())
# a = []
# for i in f:
#     st, d = [int(x) for x in i.split()]
#     a.append([st, st+d])
# a.sort(key = lambda x: x[1])
# road = [a.pop(0)]
# for i in a:
#     if i[0] >= road[-1][1]:
#         road.append(i)
# #print(len(road))
# print(road[-2])
# for i in a:
#     if i[0] > 9531:
#         print(i)
# print(10000-9816)





# f = open('files/26_9847.txt')
# n = int(f.readline())

# day = [0]*1440
# for i in f:
#     x, y = [int(x) for x in i.split()]
#     for j in range(x, y):
#         day[j]+=1

# mx = max(day)
# print(mx) #644

# for i in range(1440):
#     if day[i] == 643:
#         print(i+1)





# f = open('files/26_31165.txt')

# k, n = [int(x) for x in f.readline().split()]
# a = []

# for s in f:
#     st, ed, t = s.split()
#     a.append([int(st), int(ed), t])
# a.sort()

# sbor = [[] for i in range(k+1)]
# c = mx1 = mx2 = 0
# for i in a:
#     if i[2] == 'A':
#         for j in range(1, k+1, 2):
#             if (not sbor[j]) or (i[0] >= sbor[j][-1][1] + 5):
#                 sbor[j].append(i)
#                 c += 1
#                 mx1 = max(mx1, i[0])
#                 if i[0] == mx1:
#                     print(j)
#                 break
#     else:
#         for j in range(2, k+1, 2):
#             if (not sbor[j]) or (i[0] >= sbor[j][-1][1] + 5):
#                 sbor[j].append(i)
#                 c += 1
#                 mx2 = max(mx2, i[0])
#                 if i[0] == mx2:
#                     print(j)
#                 break
# print(c)
# mx = max(mx1, mx2)
# print(mx, mx1, mx2)




# f = open('files/26_31131.txt')
# n, k = [int(x) for x in f.readline().split()]
# a = []
# for s in f:
#     t, idd, r = s.split()
#     a.append([t, int(idd), int(r)])

# a.sort()
# d = [0]*1000000
# backup = []
# server = 0
# for t, idd, r in a:
#     if int(t[:2]) < 12:
#         d[idd] += r
#     server += r
#     if server > k:
#         backup.append(server-r)
#         server = r

# backup.sort()
# print(d.index(max(d)), backup[-1] + backup[-2])




# f = open('files/26_31232 (1).txt')
# n, k = [int(x) for x in f.readline().split()]
# a = []
# for i in f:
#     t, idd, r = i.split()
#     a.append([t, int(idd), int(r)])
# a.sort()
# obl = [0]*1000000
# backup = []
# server = 0
# for t, idd, r in a:
#     obl[idd] += r
# op = max(x for x in obl if x <= 150000)
# print(op)



# f = open('files/26_31131.txt')
# n, k = [int(x) for x in f.readline().split()]
# a = []
# for i in f:
#     t, idd, r = i.split()
#     a.append([t, int(idd), int(r)])
# a.sort()
# backup = []
# server = 0
# b = [0]*1000000
# for t, idd, r in a:
#     if int(t[:2]) < 12:
#         b[idd] += r
#     server += r
#     if server > k:
#         backup.append(server - r)
#         server = r
# backup.sort()
# print(max(b), b.index(max(b)), backup[-1] + backup[-2])







# f = open('files/26_31232 (2).txt')
# n, k = [int(x) for x in f.readline().split()]
# a = []
# for i in f:
#     t, idd, r = i.split()
#     a.append([t, int(idd), int(r)])
# a.sort()
# server = 0
# backup = []
# d = [0]*1000000
# for t, idd, r in a:
#     d[idd] += r
#     if int(t[:2]) < 12:
#         server += r
#         if server > k:
#             backup.append(server - r)
#             server = r

# mx = max(x for x in d if x <= 150000)
# print(mx, backup[-1] + backup[-2])




# f = open('files/26_31232 (2).txt')
# n, k = [int(x) for x in f.readline().split()]
# a = []
# for i in f:
#     t, idd, r = i.split()
#     a.append([t, int(idd), int(r)])
# a.sort()
# mx = 0
# d = [0]*1000000
# backup = []
# server = 0
# for t, idd, r in a:
#     d[idd] += r
#     if int(t[:2]) < 12:
#         server += r
#         if server > k:
#             backup.append(server-r)
#             server = r
# mx = max(x for x in d if x <= 150000)
# print(mx, backup[-1] + backup[-2])




# f = open('files/26_31165.txt')
# k, n = [int(x) for x in f.readline().split()]
# a = []
# for i in f:
#     st, ed, t = i.split()
#     a.append([int(st), int(ed), t])
# a.sort()
# sad = [[] for i in range(k)]
# #print(len(sad) == k)
# c = 0
# for i in a:
#     if i[2] == 'A':
#         for j in range(1, k, 2):
#             if not(sad[j]) or (i[0] >= sad[j][-1][1]+5):
#                 sad[j].append(i)
#                 c += 1
#                 break
#     else:
#         for j in range(0, k, 2):
#             if not(sad[j]) or (i[0] >= sad[j][-1][1]+5):
#                 sad[j].append(i)
#                 c += 1
#                 break
# print(c)
            





f = open('files/26_9847.txt')
n = int(f.readline())
a = []
tm = [0]*1440
for i in f:
    st, ed = [int(x) for x in i.split()]
    a.append([st, ed])

for st, ed in a:
    for j in range(st, ed):
        tm[j] += 1
#print(max(tm))

for i in range(1440):
    if tm[i] == 643:
        print(i)