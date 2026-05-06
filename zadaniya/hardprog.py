#1)
#A__7jba4.txt
#B__7jba6.txt
# f = open('files/B__7jba6.txt')
# n = f.readline()
# k = 0
# for i in f:
#     t = int(i)
#     if t % 3 == 0: k += 1
#     x = int(n) - k
#     ans1 = k*(k-1) // 2
#     ans2 = x * k
# print(ans1 + ans2)

#2)
#A__7jbaa.txt
#B__7jbab.txt
f = open('files/A__7jbaa.txt')
k9 = k3 = 0
n = f.readline()
for i in f:
    x = int(i)
    if x % 9 == 0: k9 += 1
    if x % 3 == 0: k3 += 1
    t9 = int(n) - k9
    t3 = int(n) - k3
    ans1 = k9*(k9-1)//2
    ans2 = t9*k9
    ans3 = k3*(k3-1) // 2
print(ans1 + ans2 + ans3)