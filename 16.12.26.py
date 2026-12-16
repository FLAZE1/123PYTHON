#1
# points = {"x": 10}
# a=input()
# s=points.get(a, 0)
# print(s)

#2
# s=input()
# a=input().lower()
# k={}
# for i in s.lower():
#     k[i]=k.get(i,0)+1
# print(k.get(a,0))

#3
a=input().lower().split()
s=input().lower()
b={}
for i in a:
    b[i] = b.get(i, 0) + 1
print(b.get(s, 0))