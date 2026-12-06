import sys
with open(sys.argv[1],"r") as f:
    a = f.readline()[:-1]

ind = {j:i for i,j in enumerate("roygbv")}

print("Part 1:")
c = 0
pos =0
for l in a:
    t = ind[l]
    c+=(t-pos)%6 or 6
    pos=t
print(c)

print("Part 2:")
s = set(a)
c = 0
t = 1
for l in "vbgyo":
    if l in s:
        c+=t
        t=1
    else: t+=1
print(len(a)*6-c)
