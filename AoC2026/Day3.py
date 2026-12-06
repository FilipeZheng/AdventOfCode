import sys
with open(sys.argv[1],"r") as f:
    grid = [i.strip("\n") for i in f.readlines()]

print("Part 1:")
R = len(grid)
C = len(grid[0])
c = 0
for y in range(R):
    for x in range(C):
        if grid[y][x]=='#':
            for n in range(1,min(R-y,C-x)):
                if grid[y+n][x]!='#': continue;
                if grid[y][x+n]!='#': continue;
                if grid[y+n][x+n]!='#': continue;
                c+=1
print(c)

print("Part 2:")
c = 0
for y in range(R):
    for x in range(C):
        if grid[y][x]=='#':
            for dx in range(C-x):
                for dy in range(1,R-y):
                    try:
                        if x+dx-dy<0 or grid[y+dy+dx][x+dx-dy]!='#': continue;
                        if x-dy<0 or grid[y+dx][x-dy]!='#': continue;
                        if grid[y+dy][x+dx]!='#': continue;
                        c+=1
                    except IndexError:
                        pass
print(c)
