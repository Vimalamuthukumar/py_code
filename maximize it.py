from itertools import product
k, m = map(int, input().split())
lists = []
for _ in range(k):
    row = map(int, input().split()[1:])
    lists.append([x**2 for x in row])
max_sum_mod = 0
for combo in product(*lists):
    current_val = sum(combo) % m
    if current_val > max_sum_mod:
        max_sum_mod = current_val
print(max_sum_mod)
