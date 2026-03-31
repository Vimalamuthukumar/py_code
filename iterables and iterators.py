from math import comb
n = int(input())
letters = input().split()
k = int(input())
count_a = letters.count('a')
not_a = n - count_a
total_combinations = comb(n, k)
unfavorable_combinations = comb(not_a, k)
prob_no_a = unfavorable_combinations / total_combinations
result = 1 - prob_no_a
print(f"{result:.4f}"