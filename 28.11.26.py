#1
# a=input()
# print(a.capitalize())

#2
# a=input().lower()
# b="аеёиоуыэюяaeiou"
# f=-1
# for i in b:
#     i=a.rfind(i)
#     if i>f:
#         f=i
# print(f)

#3
# a=input()
# b=""
# for i in a:
#     if i.isdigit():
#         b+=i
# if b=="":
#     print("нет")
# else:
#     print(b)

#4
# a=input()
# for i in ".,!?:;()":
#     a=a.replace(i, "")
# b=a.lower().split()
# print("-".join(b))

#СПИСКИ
# s=[1,2,3,4,5]
#1 Упорядоченная последовательность
#2 Изменяемость
# print(s[0])
# s=[[1,2,3,4,5],
#    [6,7,8,9],
#    [10,11,12,13]]
# print(s[1][2])\


#1
# s=input()
# k=int(input())
# n=list(map(int,s.split(',')))
# print(n[k])


#2
# a=list(map(int,input().split()))
# print(a[-1])

#3
# a=list(map(int,input().split()))
# A=int(input())
# B=int(input())
# s=0
# for i in a[A:B]:
#     s+=i
# print(s)

#4
# a=list(map(int,input().split()))
# s=0
# for i in a:
#     if i>0:
#         s+=1
# print(s)

#5
# a=list(map(int,input().split()))
# chet=a[::2]
# nechet=a[1::2]
#
# schet=0
# neschet=0
# for i in chet:
#     schet+=i
# for i in nechet:
#     neschet+=i
# print(schet-neschet)

#6
# a=list(map(int,input().split()))
# b=a[1]-a[0]
#
# for i in range(1,len(a)-1):
#     c=a[i+1]-a[i]
#     if c>b:
#         b=c
# print(b)

#7
# a=input().split()
# k=int(input())%len(a)
# for i in range(len(a)):
#     a[i]=int(a[i])
#
# if a!=0:
#     a=a[-k:]+a[:-k]
# print(a)



