# a = [int(x) for x in open('files/17_23276.txt')]
# a25 = max([x for x in a if abs(x) % 100 == 25])
# ans = []

# for x, y, z in zip(a, a[1:], a[2:]):
#     if (1000<=abs(x)<10000) + (1000<=abs(y)<10000) + (1000<=abs(z)<10000) <= 2 and x + y + z <= a25:
#         ans.append(x+y+z)
# print(len(ans), max(ans))

# a = [int(x) for x in open('files/17-1.txt')]
# a7 = min([x for x in a if x % 10 == 7 and 100<=x<=999])
# ans = []

# for x, y in zip(a, a[1:]):
#     if (100<=x<=999) + (100<=y<=999) == 1 and (x+y)%a7 == 0:
#         ans.append(x+y)
# print(len(ans), min(ans))

# a = [int(x) for x in open('files/17-110.txt')]
# ans = []

# for i in range(len(a) - 1):
#     if (a[i] % 3 == 0 or a[i+1] % 3 == 0) and (abs(a[i]) - abs(a[i+1])) % 73 == 0:
#         ans.append(abs(a[i] - a[i+1]))
# print(len(ans), max(ans))


# a = [int(x) for x in open('files/17-111.txt')]
# am = max([x for x in a if x % 10 == 3])
# ans = []
# for i in range(len(a) - 1):
#     if ((abs(a[i]) % 10 == 3) + (abs(a[i+1]) % 10 == 3) == 1) and ((a[i]**2 + a[i+1]**2) >= am**2):
#         ans.append((a[i]**2) + (a[i+1]**2))
# print(len(ans), max(ans))

# a = [int(x) for x in open('files/17-112.txt')]
# ost = sum(a) % 54321
# ans = []
# for i in range(len(a) - 1):
#     if (a[i] <= ost and a[i+1] <= ost) and (a[i] % 16 == 11 or a[i+1] % 16 == 11):
#         ans.append(a[i] * a[i+1])
# print(len(ans), max(ans))

# a = [int(x) for x in open('files/17-113.txt')]
# ans = []
# for i in range(len(a) - 1):
#     if ((a[i]*a[i+1]) % 15 == 0) and ((a[i] + a[i+1]) % 7 == 0):
#         ans.append(a[i] + a[i+1])
# print(len(ans), max(ans))

# a = [int(x) for x in open('files/17-116.txt')]
# am = min([x for x in a if (x >= 500 and x <= 999) or (x >= -599 and x <= 500)])
# ans = []
# for i in range(len(a) - 2):
#     if ((abs(a[i])%10==4) + (abs(a[i+1])%10==4) + (abs(a[i+2])%10==4) == 1) and ((abs(a[i] + a[i+1] + a[i+2])) % abs(am) != 0):
#         ans.append(a[i] + a[i+1] + a[i+2])
# print(len(ans), max(ans))


# a = [int(x) for x in open('files/17-117.txt')]
# a1 = [str(x) for x in open('files/17-117.txt')]
# am = max([x for x in a if x % 10 == 7])
# ans = []
# for i in range(len(a) - 2):
#     if (a1[i][0] == a1[i+1][0] == a1[i+2][0]) and (abs(a[i] + a[i+1] + a[i+2]) < am) and ((a[i]%10==7) or (a[i+1]%10==7) or (a[i+2]%10==7)) and (100<=abs(a[i]<=999) or 100<=abs(a[i+1]<=999) or 100<=abs(a[i+2]<=999)):
#         ans.append(abs(a[i]+a[i+1]+a[i+2]))
# print(len(ans), max(ans))

# a = [int(x) for x in open('files/17-117.txt')]
# am = max([x for x in a if abs(x) % 10 == 7])
# ans = []
# for i in range(len(a) - 2):



# a = [int(x) for x in open('files/17_31124.txt')]
# am = min(x for x in a if x > 0 and x % 33 == 0)
# ans = []
# for i in range(len(a) - 1):
#     if a[i] != a[i+1] and abs(a[i]-a[i+1]) % am == 0:
#         ans.append(a[i] + a[i+1])
# print(len(ans), max(ans))



# a = [int(x) for x in open('files/17_31155.txt')]
# am = len([x for x in a if abs(x) % 100 == 0])
# ans = []
# for i in range(len(a) - 1):
#     if ((a[i]<0)+(a[i+1]<0)) > 0 and (a[i] + a[i+1]) < am:
#         ans.append(a[i] + a[i+1])
# print(len(ans), max(ans))


