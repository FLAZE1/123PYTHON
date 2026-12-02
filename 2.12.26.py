#1
# a=list(map(int,input().split()))
# b=a[-3:]
# print(sum(b))

#2
# a=list(map(int,input().split()))
# b=0
# for i in a:
#     if i<0:
#         b+=1
# print(b)

#3
# a=list(map(int,input().split()))
# k=int(input())
# n=len(a)
# k=k%n
# c=a[k:]+a[:k]
# print(c[0])

#1
# a=list(map(int,input().split()))
# print(a[-1])

#2
# a=list(map(int,input().split()))
# b=a[:1]
# c=a[2:3]
# d=a[4:]
# print(b,c,d)
# print(sum(b+c+d))

#3
# a=list(map(int,input().split()))
# b=0
# for i in a:
#     if a[1]>a[2] or a[2]>1 or a[3]>a[2] or a[2]>a[3]:
#         b=i
# print(b)

#4

# a=list(map(int,input().split()))
# k=int(input())
# n=len(a)
# k=k%n
# c=a[k:]+a[:k]
# print(c[0])

# a=[]
# a.append(10)#аналог []+[1]
# print(a)

# a=[1,2,3,4,4,5,5,5,22,2,23]
# b=[]
# b.extend(a) #расширяет список переданным множеством
# print(b)

# insert вставляет элемент по индексу со сдвигом вправо
# a=[1,2,3,4,4,5,5,5,22,2,23]
# a.insert(6,[20,30,20])
# print(a)

#remove удаляет элемент из списка по значению
# a=[1,2,3,4,4,5,5,5,22,2,23]
# a.remove(1)
# print(a)

#pop удаляет элемент по индексу
# a=[1,2,3,4,4,5,5,5,22,2,23]
# a.pop(0)
# print(a)
# a.index(23) возвращает индекс элемента

# a.count(1) #возвращает количество элементов
# a=[1,2,3,4,4,5,5,5,22,2,23]
# ac=a.copy() #
# ac.append(100)
# print(ac,a)


# a=[1,2,3,4,4,5,5,5,22,2,23]
# a.clear() чистит список
# print(a)

# a=[1,2,3,4,4,5,5,5,22,2,23]
# a.sort(reverse=True) сортирует список (reverse=True сортировка в обратном порядке)
# print(a)

# a=[1,2,3,4,4,5,5,5,22,2,23]
# a.reverse() переворачивает список
# print(a)

# max() min() sum()
# a=[1,2,3,4,4,5,5,5,22,2,23]
# print(sum(a),max(a),min(a))

#map применяет .. к каждому элементу массива

#1
# a=list(map(int,input().split()))
# x=int(input())
# a.append(x)
# b=0
# for i in a:
#     b+=1
# print((b))

#2
# a=list(map(int,input().split()))
# k=int(input())
# print(a.pop(k))

#3
a=list(map(int,input().split()))
x=int(input())
if x in a:
    a.remove(x)
print(sum(a))
