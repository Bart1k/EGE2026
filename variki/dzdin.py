f = open('files/dz1a.txt')
n = int(f.readline())
k3 = ans = 0
for i in range(n):
    x = int(f.readline())
    if x % 3 == 0:
        ans += i
        k3 += 1
    else:
        ans += k3
print(ans)