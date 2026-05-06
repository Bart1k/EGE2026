# a = [int(x) for x in open('17__1z92u.txt')]
# a4 = [int(x) for x in a if x % 4 == 0]
# ans = []

# for i in range(len(a) - 1):
#     if a[i] > (sum(a4) / len(a4)) or a[i + 1] > (sum(a4) / len(a4)):
#         ans.append(a[i] + a[i+1])
# print(len(ans) , max(ans))


# a = [int(x) for x in open('17__1z92t.txt')]
# mx = max([int(x) for x in a if x % 8 == 0])
# ans = []

# for i in range(len(a) - 1):
#     if a[i] > mx or a[i + 1] > mx:
#         ans.append(a[i] + a[i+1])
# print(len(ans) , min(ans))
    


# a = [int(x) for x in open('17__1z92x.txt')]
# ans = []

# for i in range(len(a) - 2):
#     if (a[i] % 10 == 7 or a[i+1] % 10 == 7 or a[i+2] % 10 == 0) and ((a[i] + a[i+1] + a[i+2]) % 6 == 0):
#         ans.append(a[i] + a[i+1] + a[i+2])
# print(len(ans) , min(ans))

# a = [int(x) for x in open('17__1z92y.txt')]
# ans = []

# for i in range(len(a) - 1):
#     if a[i] % 5 == 2 or a[i+1] % 5 == 2:
#         ans.append(a[i] + a[i+1])
# print(len(ans) , max(ans))

# a = [int(x) for x in open('Задание_17__ra5b__t7ue.txt')]
# ans = []
# a137 = []

# for i in range(len(a) - 1):
#     if (a[i] * a[i+1]) % 100 // 10 == 6:
#         ans.append(a[i] + a[i+1])
#         if (a[i] + a[i+1]) % 137 == 0:
#             a137.append(a[i] + a[i+1])
# print(len(ans), max(a137))

# a = [int(x) for x in open('Задание_17__rg3t.txt')]
# ans = []
# ans1 = []


# for i in range(len(a) - 1):
#     ans1.append(a[i] + a[i+1])
#     if abs(a[i] - a[i+1]) % 15 == 0:
#         ans.append(a[i] + a[i+1])
# print(len(ans), max(ans1))


# a = [int(x) for x in open('dz17-10__tccj.txt')]
# ans = []

# for i in range(len(a) - 1):
#     if (a[i] > 0 and a[i] < 500) or (a[i+1] > 0 and a[i+1] < 500):
#         ans.append(a[i] + a[i+1])
# print(len(ans) , max(ans))

a = [int(x) for x in open('files/dz17-11__tcck.txt')]
ans = []

for i in range(len(a) - 1):
    if ((a[i]+a[i+1])% 3 == 0 and (a[i]+a[i+1])% 6 != 0) and (abs(a[i]*a[i+1]) % 10 == 8):
        ans.append(a[i] + a[i+1])
print(len(ans), max(ans))