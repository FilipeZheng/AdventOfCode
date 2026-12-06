import sys
with open(sys.argv[1],"r") as f:
    a = [i[1:-1] for i in f.readline().split(" ")]

def parse_f(inp):
    if inp == "bksp":
        def backspace(s): return "0"if len(s)<=1 else s[:-1]
        return backspace
    if inp == "oct":
        def octal(s): return oct(int(s))[2:]
        return octal
    if inp[0] == "*":
        m = int(inp[1:])
        def multiply(s):
            nonlocal m
            return str(m*int(s))
        return multiply
    if inp[0] == "/":
        d = int(inp[1:])
        def divide(s):
            nonlocal d
            return str(int(s)//d)
        return divide
    if len(inp) == 1:
        def append(s):
            nonlocal inp
            return s+inp
        return append
    a,b = inp[0],inp[3]
    def replace(s):
        nonlocal a,b
        return s.replace(a,b)
    return replace

a = list(map(parse_f,a))

print("Part 1")

cache = {"0"}
S = {"0"}

for k in range(3):
    S = {t for i in S for f in a if not(t:=f(i))in cache}
    cache|=S

print(sum(set(map(int,cache))))

print("Part 2")

cache = {"0"}
S = {"0"}
while S:
    S = {t for i in S for f in a if (t:=int(f(i)))<10000 and not (t:=str(t)) in cache}
    cache|=S
print(sum(map(int,cache)))
