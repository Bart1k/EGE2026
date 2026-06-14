def f(x):
    p = 66 <= x <= 67
    o = 32 <= x <= 125
    t = 30 <= x <= 491
    a = a1 <= x <= a2
    return (not a) <= (p or not o or not t)
ox = [dx for x in (66, 67, 32, 125, 30, 491) for dx in (x-0.01, x, x+0.01)]
m = []
for a1 in ox:
    for a2 in ox:
        if a2 > a1 and all(f(x)==1 for x in ox):
            m.append(a2-a1)
print(min(m))