n = int(input())
storage_set = set(map(int, input().split()))
num_ops = int(input())
for _ in range(num_ops):
    operation = input().split()[0]
    other_set = set(map(int, input().split()))
    getattr(storage_set, operation)(other_set)
print(sum(storage_set))
