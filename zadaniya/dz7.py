# a = [int(x) for x in open('files/5__1vf59.txt')]
# ans = []
# c = 0

# for i in range(len(a) - 2):
#     k = 0
#     if a[i] % 2 == 0:
#         k += 1
#     if a[i+1] % 2 == 0:
#         k += 1
#     if a[i+2] % 2 == 0:
#         k += 1
#     if k == 1 and min(a[i], a[i+1], a[i+2]) + max(a[i],a[i+1],a[i+2]) < sum(a)/len(a):
#         c += 1
#         ans.append(a[i] + a[i+1] + a[i+2])
# print(c , max(ans))


# a = [int(x) for x in open('files/17_4__2j8dz.txt')]
# cmax10 = max([j for j in a if j % 100 == 10])
# ans = []
# c = 0

# for i in range(len(a) - 2):
#     k = 0
#     if 10<=a[i]<=99:
#         k += 1
#     if 10<=a[i+1]<=99:
#         k += 1
#     if 10<=a[i+2]<=99:
#         k += 1
#     if k == 2: 
#         if a[i] + a[i+1] + a[i+2] > cmax10:
#             c += 1
#             ans.append(a[i] + a[i+1] + a[i+2])
# print(c, min(ans))



a = [int(x) for x in open('files/3__1n2ur.txt')]
ans = []
sum_of_max = 0  

for i in range(len(a) - 2):
    k = 0
    if a[i] % 16 == 0:
        k += 1
    if a[i+1] % 16 == 0:
        k += 1
    if a[i+2] % 16 == 0:
        k += 1
    
    if k >= 2:
        current_max = max(a[i], a[i+1], a[i+2]) 
        sum_of_max += current_max  
        ans.append(a[i] + a[i+1] + a[i+2]) 

print(len(ans), sum_of_max) 