#1
# a=tuple(map(int,input().split()))
# print(a[0]*a[1]*a[2])

#2
# a=tuple(map(int,input().split()))
# s=sorted(a)
# print(s[-1]-s[0])

#3
# a=tuple(map(int,input().split()))
# b=sum(a)//len(a)
# c=0
# for i in a:
#     if i>b:
#         c+=1
# print(c)

#Множества
#неиндексируемая последовательность
#set
#неупорядоченная последовательность
# s={1,2,3,4,5,5,3,2,3,4,4}
# print(s)

# s={2}
# s.add(1) добавление
# print(s)

#удаление элемента
# s.remove()
# s.discard(8) не вернет ошибку
# s.clear() чистит последовательность

# s1={5,6,7,8,9,10}
# s2={0,1,2,3,4,5,9}
# set3=s1.union(s2)     #объединение
# s1.update(s2)
# print(set3)


# s1={5,6,7,8,9,10}
# s2={0,1,2,3,4,5,9}
#
# set3=s1.intersection(s2)
# set3=s1.intersection_update(s2)        #пересечение
# print(set3)

#разность

# s1={5,6,7,8,9,10}
# s2={0,1,2,3,4,5,9}

# set3=s1.difference(s2)
# s1.difference_update(s2)

#симметрическая разность
# set3=s1.symmetric_difference(s2)
# s1.symmetric_difference_update(s2)

#1
# s=input()
# b=set(s.split())
# print(len(b))

#2
# a=input()
# c=input()
# b=set(a.split())
# b.discard(c)
# print(len(b))

#3
# a=input()
# b=input()
# a1=set(a.split())
# b1=set(b.split())
# s=a1.union(b1)
# print(len(s))

#4
# a=set(input().split())
# b=set(input().split())
# c=set(input().split())
#
# print(len(a.intersection(b).difference(c))+len(a.intersection(c).difference(b))+len(b.intersection(c).difference(a)))


#5
# a=set(input())
# b=set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
# c=set('0123456789')
# if a.intersection(b) and a.intersection(c):
#     print("принято")
# else:
#     print("отказ")

#6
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














