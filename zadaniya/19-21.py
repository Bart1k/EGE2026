# def f(s, m):
#     if s >= 25: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+2, m - 1), f(s*2, m - 1)]
#     return any(h) if (m-1)% 2 == 0 else all(h)
# print('19)', [s for s in range(1, 25) if f(s, 2)])
# print('20)', [s for s in range(1, 25) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(1, 25) if not f(s, 2) and f(s, 4)])

#2)с поражением
# def f(s, m):
#     if 45<=s<=112: return m % 2 == 0
#     if s > 112: return m % 2 != 0
#     if m == 0: return 0
#     h = [f(s+2, m-1), f(s*3, m-1)]
#     return any(h) if (m-1) % 2 == 0 else all(h)
# print('19)', [s for s in range(1, 45) if f(s, 2)])
# print('20)', [s for s in range(1, 45) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(1, 45) if not f(s, 2) and f(s, 4)])

#3)2 кучки
# def f(s1, s2, m):
#     if s2+s2>=45: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s1+1,s2,m-1), f(s1*3, s2, m-1), f(s1, s2+1, m-1), f(s1, s2*3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 41) if f(4, s, 2)])#для 19 задачи меняем all на any(после неудачного первого хода Пети)
# print('20)', [s for s in range(1, 41) if not f(4, s, 1) and f(4,s, 3)])
# print('21)', [s for s in range(1, 41) if not f(4,s, 2) and f(4,s, 4)])

#4)
# def f(s, m):
#     if s >= 132: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+3, m-1), f(s+6, m-1), f(s*3, m-1)]
#     return any(h) if (m-1) %2 == 0 else all(h)
# print('19)', [s for s in range(1, 132) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(1, 132) if not f(s, 1) and not f(s, 2) and f(s, 3)])
# print('21)', [s for s in range(1, 132) if not f(s, 2) and f(s, 4)])

#5)
# def f(s, m):
#     if s <= 87: return m%2 == 0
#     if m == 0: return 0
#     h = [f(s-2, m-1), f(s//2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(88,1000) if not f(s,1) and f(s, 2)])
# print('20)', [s for s in range(88,1000) if not f(s,1) and f(s, 3)])
# print('21)', [s for s in range(88,1000) if not f(s,2) and f(s, 4)])

#6)
# def f(s, m):
#     if s >= 128: return m%2==0
#     if m == 0: return 0
#     h = [f(s+2, m-1), f(s+5, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 128) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(1, 128) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(1, 128) if not f(s, 2) and f(s, 4)])

#7)
# def f(s, m):
#     if s <= 11: return m %2 == 0
#     if m == 0: return 0
#     h = [f(s-3, m-1), f(s-7, m-1), f(s//3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(12, 1000) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(12, 1000) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(12, 1000) if not f(s, 2) and f(s, 4)])


#8)
# def f(s, m):
#     if s <= 16: return m%2 == 0
#     if m == 0: return 0
#     h = [f(s-3, m-1), f(s-8, m-1), f(s//3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(17, 1000) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(17, 1000) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(17, 1000) if not f(s, 2) and f(s, 4)]) 


def f(s1, s2, m):
    if s1 + s2 >= 45: return m % 2 == 0
    if m == 0: return 0
    h = [f(s1+s2, s2, m-1), f(s1, s1+s2, m-1)]
    return any(h) if (m-1)%2==0 else any(h)
print(19, [s for s in range(1, 37) if f(6, s, 2)]) 