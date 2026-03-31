from itertools import groupby
s = input().strip()
groups = []
for k, g in groupby(s):
    count = len(list(g))
    groups.append((count, int(k)))
print(*(groups))
