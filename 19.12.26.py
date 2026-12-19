#1
# a=input().split()
# print(a[-3:][0])

#2
# a=list(map(int, input().split()))
# b=0
# for i in a:
#     if i>30:
#         b+=i
# print(b)

#3
# a=tuple(input().split())
# b=tuple(input().split())
#
# c=a[::-1]
# d=b[::-1]
# if c<b:
#     print("второй")
# elif c>b:
#     print("первый")
# else:
#     print("одинаково")

#4
# n=int(input())
# a=[]
# b=0
# for i in range(n):
#     a.append(tuple(map(int, input().split())))
#
# for j,k in a:
#     b+=j*k
# print(b)

#1
# a=input()
# b=input()
# a1=set(a.split())
# b1=set(b.split())
# s=a1.intersection(b1)
# print(len(s))

#2
# a=input().split()
# b=set()
#
# for i in a:
#     b.add(int(i))
# print(sum(b))

#3
# a=input().split()
# b=input().split()
# a1=set()
# b1=set()
# for i in a:
#    a1.add(i)
# for j in b:
#     b1.add(j)
# print(len(a1.symmetric_difference(b1)))


#4
# a=set(input().split())
# b=set(input().split())
# c=set(input().split())
#
# print(len(a&b or a&c or b&c))

#5
# bills = {100: 20, 500: 12, 1000: 4}
# key=int(input())
# print(bills.get(key))


#6
# b=input().split()
# a=dict.fromkeys(b,0)
# print(len(a))

#7
# a=input().split()
# c={}
# rrr=0
# for i in a:
#     flight,status=i.split(":")
#     c[flight]=status
# for flight,status in c.items():
#     print(flight,status)
#     if status=="задержан":
#         c[flight]="отменен"
# for status in c.values():
#     if status=="отменен":
#         rrr+=1
# print(rrr)

#8
# s=input()
#
# k={}
# for i in range(len(s)-1):
#     pair=s[i:i+2]
#     k[pair]=k.get(pair,0)+1
#
# print(k[input()])


#9
a=input().lower()
b=set()
for i in a:
    if i.isalpha():
        b.add(i)
print(len(b))











