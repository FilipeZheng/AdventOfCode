import sys
with open(sys.argv[1],"r") as f:
    a = [i.strip("\n") for i in f.readlines()]

print("Part 1")
c=0
for i in a:
    for k in range(1,1+len(i)):
        for j in range(k):
            if len(set(i[j::k])-{'?'}) >1:
                break
        else :
            c+=k
            break

print(c)

print("Part 2")

i = "".join(a)
for k in range(1,1+len(i)):
    for j in range(k):
        if len(set(i[j::k])-{'?'}) >1:
            break
    else :
        print(k)
        break
