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
n=int(input())
a=[]
b=0
for i in range(n):
    a.append(tuple(map(int, input().split())))

for j,k in a:
    b+=j*k
print(b)
