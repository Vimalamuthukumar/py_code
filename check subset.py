for _ in range(int(input())):
    len_a = int(input())
    set_a = set(input().split())
    len_b = int(input())
    set_b = set(input().split())
    print(set_a.issubset(set_b))
