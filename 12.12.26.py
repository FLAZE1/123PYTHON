#1
# a=input()
# b=input()
# a1=set(a.split())
# b1=set(b.split())
# s=a1.intersection(b1)
# print(len(s))

#2
# a=input()
# b=input()
# a1=set(a.split())
# b1=set(b.split())
# print(len(a1-b1))

#4
# a=input()
# b=list(map(int,a.split()))
# c=set(b)
# print(len(b)-len(c))

#1
# a=input()
# print(len(set(a)))

#2
# a=set(input().split())
# b=set(input().split())
# c=set(input().split())
#
# print(len(a.intersection(b).difference(c))+len(a.intersection(c).difference(b))+len(b.intersection(c).difference(a)))

#3
# a=set()
# while True:
#     b=input()
#     if b=='стоп':
#         break
#     if b[0]=="+":
#         a.add(b[1:])
#     else:
#         a.discard(b[1:])
# print(len(a))

#Словари

#s={}
# s={"key":"value","key2":"value2"} #mapping
# my_dict=dict([("key1","value 1"),("key2","value 2")])
# print(my_dict)

# s={"key":"value","key2":"value2"}
# del s["key"]
# print(s)
#
# d={
#     "ключ 1":1,
#     "ключ 2":2,
#     "ключ 3":3
# }
#
# for i in d.items(): #items - возвращает список кортежа формата [(ключ значение)]
#     print(i[0])

#get(key,default) - возвращает значение по ключу, ключа нет - default
# print(d.get("ключ 5"),d["ключ 1"])

# d.pop("Ключ 1") #удаляет элемент по ключу
# print(d)

#pipitem - удаляет последний и возвращает последний элемент


# d.clear() #

# val=d.setdefault("Ключ 4",4) как get но создает ключ со значением если его нет
# print(val,d)

# keys=["df","sd","asd"]
# new=dict.fromkeys(keys,"любое")
# print(new)


#1
# a={"яблоки":100,"бананы":150,"груши":120}
# b=input()
# print(a[b])

#2
# stock={"мышь": 4, "клавиатура": 2}
# a=int(input())
# stock["мышь"]+=a
# print(stock["мышь"])

#3
# prices = {"молоко": 80, "хлеб": 50, "яйца": 100}
# a=input()
# print(prices.pop(a,0))

#4
# a=input().split()
# c={}
# for i in a:
#     c[i]=c.get(i,0)+1
# b=[]
# for j in c.values():
#     if j>1:
#         b.append(j)
#
# print(len(b))

#5
a=input().lower().split()
s=input().lower()
b={}
for i in a:
    b[i] = b.get(i, 0) + 1
print(b.get(s, 0))