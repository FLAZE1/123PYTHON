from math import*
#1
# a=input().split()
# b=input().split()
# a.extend(b)
# print(len(a))

#2
# a=list(map(int,input().split()))
# b=sum(a)//len(a)
# while b in a:
#     a.remove(b)
# print(sum(a))

#3
# a=input().split()
# b=input().strip()
#
# c=a.index(b)
# f=c-2
# if f<0:
#     f=0
#
# a.pop(c)
# a.insert(f,b)
# print(a.index(b)+1)

#1
# a=list(map(int,input().split()))
# x=int(input())
# a.append(x)
# print(len(a))

#2
# a=list(map(int, input().split()))
# x=int(input())
#
# if a.count(x) < 2:
#     print(-1)
# else:
#     c=a.index(x)
#     b=a.index(x,c+1)
#     print(b)

#3
# a=list(map(int,input().split()))
# for i in a.copy():
#     if i%4==0:
#         a.remove(i)
# print(sum(a))

#4
# a=input().split()
# b=a.pop()
# a.insert(0,b)
# print(a[-1])


#tuple
#min max sum len in index
# a=(1,2,(3,4),5,6,7)
# print(a)
#
# temp=(1,2,3,4)
# a,*b=temp
# print(a,b)

# s=[(1,2),(3,4),(5,6),(7,8),(9,10)]
#
# for r1,r2 in s:
#     print(r1+r2)

# s=[([1,2],3),["XY",6]]
#
# for (i,k),j in s:
#     print(i,k,j)

#1
# a,b,c=map(int,input().split())
# bb=(a,b,c)
# bg=bb[0]*bb[1]*bb[2]
# print(bg)

#2
# a=tuple(map(int,input().split()))
# first,*rest=a
# print(sum(rest))

#3
# a,b,c=map(int,input().split())
# if a<=23 and b<=59 and c<=59:
#     a=a*3600
#     b=b*60
#     k = (a, b, c)
#     print(sum(k))

#4
# a=tuple(map(int,input().split()))
# b=0
# v=0
# c=0
# for i in a:
#     if i==b:
#         v+=1
#     else:
#         v=1
#     b=i
#     if v>c:
#         c=v
# print(c)

#5
