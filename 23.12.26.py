#1
# n=int(input())
# korabli=set()
# for i in range(n):
#     korabli.add(tuple(map(int,input().split())))
#
# m=int(input())
# popadaniya=set()
# l=0
# for i in range(1,m+1):
#     shot=tuple(map(int,input().split()))
#     if shot in korabli:
#         popadaniya.add(shot)
#         if popadaniya==korabli:
#             l=i
# print(l)


#2
# n=int(input())
# name=[]
# hobbies=[]
# l=-1
# for i in range(n):
#     a=input().split()
#     name.append(a[0])
#     hobbies.append(set(a[1:]))
#
# for i in range(n):
#     others=set()
#     for j in range(n):
#         if i!=j:
#             others|=hobbies[j]
#     unique_count=len(hobbies[i]-others)
#     if unique_count>l:
#         l=unique_count
#         k=name[i]
# print(k)


#3
n=int(input())
a={}
b={}
k=0
for i in range(1,n+1):
    for j in set(input().split()):
        a.setdefault(j,set()).add(i)
for j in set(input().split()):
    for i in a.get(j,()):
        b[i]=b.get(i,0)+1

for i in b:
    if b[i]>b.get(k, 0):
        k=i

print(k)