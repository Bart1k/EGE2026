a = [int(x) for x in open('files/17_7619.txt')]
am = max(x for x in a if x > 0 and 10 <= x <= 99)
ans = []
for i in range(len(a) - 1):
    if (10<=a[i]<=99) + (10<=a[i+1]<=99) == 1 and (a[i]+a[i+1]) % am == 0:
        ans.append(a[i]+a[i+1])
print(len(ans), max(ans))