m = int(input())
a = set(map(int, input().split()))
n = int(input())
b = set(map(int, input().split()))
diff = sorted(a.symmetric_difference(b))
for i in diff:
    print(i)
