# from math import dist

# f = open('files/27__790eo.txt')
# s = f.readline()
# stars = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], [], []]
# for i in stars:
#     x, y = i
#     if y < 5:
#         clusters[0].append(i)
#     elif x < 5:
#         clusters[1].append(i)
#     else:
#         clusters[2].append(i)

# sx = sy = 0
# for j in range(3):
#     mn = 100005000
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]

# px = sx / 3
# py = sy / 3
# print(int(px*1000), int(py*1000))
#2795 8742

#ДЗ
#1)
#from math import dist

#А
# f = open('files/27_A_1__4uxdd.txt')
# s = f.readline()
# stars = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], []]
# for i in stars:
#     x, y = i
#     if x < -30:
#         clusters[0].append(i)
#     else:
#         clusters[1].append(i)

# sx = sy = px = py = 0
# for j in range(2):
#     mn = 10005000
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]

# px = sx / 2
# py = sy / 2
# print(int(abs(px*1000)), int(abs(py*1000)))
# #Б
# f = open('files/27_B_1__4uxdf.txt')
# s = f.readline()
# stars = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], [], [], []]
# for i in stars:
#     x, y = i
#     if x > 10 and y > 0:
#         clusters[0].append(i)
#     elif y < 0:
#         clusters[1].append(i)
#     elif x < -20:
#         clusters[2].append(i)
#     else:
#         clusters[3].append(i)

# sx = sy = px = py = 0
# for j in range(4):
#     mn = 110005000
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]

# px = sx / 4
# py = sy / 4
# print(int(abs(px*1000)), int(abs(py*1000)))


#2)
#А)
# f = open('files/27_A_2__4uxf2.txt')
# s = f.readline()
# stars = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], [], [], [], []]
# for i in stars:
#     x, y = i
#     if x > 0 and y < 0:
#         clusters[0].append(i)
#     elif x > 0 and y > 0:
#         clusters[1].append(i)
#     elif y < -30:
#         clusters[2].append(i)
#     elif x < -35:
#         clusters[3].append(i)
#     else:
#         clusters[4].append(i)

# sx = sy = px = py = 0
# for j in range(5):
#     mn = 100050050
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]
# px = sx / 5
# py = sy / 5
# print(int(abs(px*1000)), int(abs(py*1000)))

# #Б
# f = open('files/27_B_2__4uxf3.txt')
# s = f.readline()
# stars = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], [], []]
# for i in stars:
#     x, y = i
#     if x > 0:
#         clusters[0].append(i)
#     elif x > - 20:
#         clusters[1].append(i)
#     else:
#         clusters[2].append(i)

# sx = sy = px = py = 0
# for j in range(3):
#     mn = 102301200123
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]
# px = sx / 3
# py = sy / 3
# print(int(abs(px*1000)), int(abs(py*1000)))


#3)
#A)
# f = open('files/27_A_3__4uxh4.txt')
# s = f.readline()
# stars = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], [], [], [], []]
# for i in stars:
#     x, y = i
#     if x > 0 and y < 0:
#         clusters[0].append(i)
#     elif x < 0 and y < 0:
#         clusters[1].append(i)
#     elif x < 0 and y > 0:
#         clusters[2].append(i)
#     elif x < 5.1 and y > 0:
#         clusters[3].append(i)
#     else:
#         clusters[4].append(i)

# sx = sy = px = py = 0
# for j in range(5):
#     mn = 10230124132
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]
# px = sx / 5
# py = sy / 5
# print(int(px*100), int(py*100))

# #Б
# f = open('files/27_B_3__4uxh6.txt')
# s = f.readline()
# stars = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], [], [], []]
# for i in stars:
#     x, y = i
#     if x > 3.1 and y < 5.1:
#         clusters[0].append(i)
#     elif x < 3.5 and y < 5.1:
#         clusters[1].append(i)
#     elif x < 3.5 and y > 5.5:
#         clusters[2].append(i)
#     else:
#         clusters[3].append(i)
    
# sx = sy = px = py = 0
# for j in range(4):
#     mn = 129031924124
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]
# px = sx / 4
# py = sy / 4
# print(int(px*100), int(py*100))

#8241
#А
# f = open('files/27-96a.txt')
# s = f.readline()
# stars = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], []]
# for i in stars:
#     x, y = i
#     if x < 5:
#         clusters[0].append(i)
#     else:
#         clusters[1].append(i)

# sx = sy = px = py = 0
# for j in range(2):
#     mn = 12039123912
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]
# px = sx / 2
# py = sy / 2
# print(int(abs(px*10000)), int(abs(py*10000)))


#18
# from math import dist

# f = open('files/1A__4vjfn.txt')
# a = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], []]
# for i in a:
#     x, y = i
#     if y < 6 and x > 0:
#         clusters[0].append(i)
#     elif y > 6 and x > 0:
#         clusters[1].append(i)
# sx = sy = px = py = 0
# for j in range(2):
#     mn = 100050000
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]

# px = sx / 2
# py = sy / 2
# print(int(px*1000), int(py*1000))

# f = open('files/1B__4vjfp.txt')
# a = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], [], []]
# for i in a:
#     x, y = i
#     if x < 4:
#         clusters[0].append(i)
#     elif y < 8 and x > 4:
#         clusters[1].append(i)
#     elif y > 8 and y < 15 and x > 0:
#         clusters[2].append(i)
# sx = sy = px = py = 0
# for j in range(3):
#     mn = 10005000
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]
# px = sx / 3
# py = sy / 3
# print(int(px*1000), int(py*1000))

#2)
# from math import dist
# f = open('files/2A__4vlbc.txt')
# a = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], [], []]
# for i in a:
#     x, y = i
#     if x > 10 and y > -5 and y < 5:
#         clusters[0].append(i)
#     elif x > 0 and y > 4 and y < 10:
#         clusters[1].append(i)
#     elif y > 10 and y < 20 and x > -5:
#         clusters[2].append(i)
# sx = sy = px = py = 0
# for j in range(3):
#     mn = 10000500005005050
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]

# px = sx / 3
# py = sy / 3
# print(abs(int(px*1000)), abs(int(py*1000)))

# f = open('files/2B__4vlbe.txt')
# a = [list(map(float, i.replace(',', '.').split())) for i in f]
# clusters = [[], [], [], []]
# for i in a:
#     x, y = i
#     if x > 0 and y > 0 and y < 10:
#         clusters[0].append(i)
#     elif y > 8 and y < 15 and x < 0:
#         clusters[1].append(i)
#     elif y < 8 and y > 0 and x < -5:
#         clusters[2].append(i)
#     elif y < - 10 and x < - 5:
#         clusters[3].append(i)
# sx = sy = px = py = 0
# for j in range(4):
#     mn = 1000050050505
#     for star in clusters[j]:
#         sm = 0
#         for i in clusters[j]:
#             sm += dist(star, i)
#         if sm < mn:
#             mn = sm
#             cnt = star
#     sx += cnt[0]
#     sy += cnt[1]
# px = sx/4
# py = sy/4
# print(abs(int(px*1000)), abs(int(py*1000)))



#поиск ср арифм центров абсцисс и ординат центров кластеров
clustersA = [[], []]
for s in open('файл'):
    x, y = [float(c) for c in s.split()]
    if x < 3:
        clustersA[0].append([x , y])
    else:
        clustersA[1].append([x, y])
def dist(p1, p2):#дистанция между точками
    x1, y1, x2, y2 = *p1, *p2
    return ((x1-x2)**2 + (y1-y2)**2)**0.5

from math import *
def cent(kl):
    m = []
    for p in kl:
        sm = sum(dist(p, p1) for p1 in kl)
        m.append([sm,p])
    return min(m)[1]
centerA = [cent(kl) for kl in clustersA]
pxA = sum(x for x, y in centerA)/2*10000
pyA = sum(y for x, y in centerA)/2*10000
print(int(pxA), int(pyA))
