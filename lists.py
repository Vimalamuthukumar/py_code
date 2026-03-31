if __name__=='__main__':
    N=int(input())
    my_list=[] 
    for _ in range(N):
        command=input().split()
        cmd_name=command[0]
        if cmd_name=='insert':
            my_list.insert(int(command[1]),int(command[2]))
        elif cmd_name=='print':
            print(my_list)
        elif cmd_name=='remove':
            my_list.remove(int(command[1]))
        elif cmd_name=='append':
            my_list.append(int(command[1]))
        elif cmd_name=='sort':
            my_list.sort()
        elif cmd_name=='pop':
            my_list.pop()
        elif cmd_name=='reverse':
            my_list.reverse()
