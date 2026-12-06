import sys
from collections import defaultdict
with open(sys.argv[1],"r") as f:
    a = [i.strip("\n") for i in f.readlines()]

edges = defaultdict(list)

for i in a:
    t = i.split("-")
    t0 = int(t[0])
    for i in t[1].split(","):
        i = int(i)
        edges[t0].append(i)
        edges[i].append(t0)

print("Part 1")
nodes = set(edges.keys())
side = int(len(nodes)**(1/2))
for i,j in edges.items():
    if len(j)==2:
        cache = {i}
        l = {i}
        for _ in range(side-1):
            l = {j for i in l for j in edges[i] if not j in cache}
            cache|=l
        nodes&=l
print(nodes.pop())

print("Part 2")

pascal = [[1]]
for i in range(side):
    l = pascal[-1]
    pascal.append([1]+[l[i]+l[i+1] for i in range(len(l)-1)]+[1])

coords= [0,(47,30),(29,59),(56,35)]
def bfs(start):
    cache = {start}
    l = {start:1}
    while not 2026 in l:
        nl = {}
        for i,j in l.items():
            for n in edges[i]:
                if n in cache: continue
                if not n in nl:
                    nl[n]=0
                nl[n]+=j
        cache|=set(nl)
        l = nl
    return l[2026]


def search(t, start):
    candidates = set()
    x,y = coords[start]
    for i,line in enumerate(pascal):
        for j,n in enumerate(line):
            if n==t:
                for d1,d2 in ((i-j,j),(i-j,-j),(-i+j,j),(-i+j,-j)):
                    candidates.add((x+d1,y+d2))
                    candidates.add((x+d2,y+d1))
    return candidates

print(*(search(bfs(3),3) & search(bfs(1),1) & search(bfs(2),2)).pop(),sep=",")
