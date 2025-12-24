n = list(map(int,input().split()))
l=int(input())
m = int(input())
sums=[]
for i in range(len(n)):
    if i%m==0:
        sums.append(n[i])
print(sum(sums))