# from re import *
# s = '1234привет232198321какдела23213хз'
# p = '[а-я]+'

# for i in finditer(p, s):
#     res = i.group()
#     print(res)


# from re import *
# s  = '1+0AB2371723*23123+123123+333'
# nm = r'([1-9][0-9]*|0)'
# exp = rf'AB{nm}([*+]{nm})*'
# fn = finditer(exp, s)
# for i in fn:
#     print(i.group())




# from re import *
# f = open('files/24.txt')
# s = f.readline()
# nm = r'([ABCDEF][ABCDEF]*|0)'
# exp = rf'{nm}([*+]{nm})*'
# mx = 0
# fn = finditer(exp, s)    
# for i in fn:
#     t = i.group()
#     if len(t) > mx:
#         mx = len(t)
# print(mx)


# from re import *
# s = 'любая строка'
# #нам надо четное число -> запятая -> нечетное число
# nmc = r'([1-9][0-9]*[02468]|[02468])'
# nmn = r'([1-9][0-9]*[13579]|[13579])'
# exp = rf'{nmc},{nmn}'
# mx = 0
# fn = finditer(exp, s)    
# for i in fn:
#     t = i.group()
#     if len(t) > mx:
#         mx = len(t)
# print(mx)

#регулярка для поиска чисел кратных 25
m = r'[1-9][0-9]*(00|([257]5)){1}|[257]5'
msk = rf'{m}+([+/]{m})+{1, 10}'
