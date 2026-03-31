n = int(input())
s = set(map(int, input().split()))
num_commands = int(input())
for _ in range(num_commands):
    command = input().split()  
    action = command[0]
    if action == "pop":
        s.pop()
    elif action == "remove":
        s.remove(int(command[1]))
    elif action == "discard":
        s.discard(int(command[1]))
print(sum(s))
