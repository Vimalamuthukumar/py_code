import re
import sys
line = sys.stdin.readline()
n, m = map(int, line.split())
matrix = []
for _ in range(n):
    row = sys.stdin.readline().replace('\n', '').replace('\r', '')
    matrix.append(row.ljust(m)[:m])
decoded_string = "".join(["".join(column) for column in zip(*matrix)])
pattern = r'(?<=[a-zA-Z0-9])[^a-zA-Z0-9]+(?=[a-zA-Z0-9])'
print(re.sub(pattern, ' ', decoded_string))
