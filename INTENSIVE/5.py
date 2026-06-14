def cc(x):
    s = ''
    while x > 0:
        s = str(x%3) + s
        x //= 3
    return s

ans = []
for n in range(1, 1000):
    b = cc(n)
    if n % 5 != 0:
        b = b[:-1] + b[0] + cc(n%5)
    else:
        b = b + b[-1] + b[-1]
    r = int(b, 3)
    if r > 123:
        ans.append(r)
print(min(ans))
        