import sys
with open(sys.argv[1],"r") as f:
    a = f.readlines()


occ={}
for n in a:
    n=int(n[:-1])
    if not n in occ: occ[n]=0
    occ[n]+=1

print("Part 1:")

l = sorted(occ.items(),key=lambda x:-x[1])
c=1
for n,C in l[:3]:
    c*=n

print(c)

print("Part 2:")

c=1
for n,C in l[-3:]:
    c*=n
print(c)
