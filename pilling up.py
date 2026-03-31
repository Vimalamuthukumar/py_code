from collections import deque
def can_stack(cubes):
    left = 0
    right = len(cubes) - 1
    last_cube = float('inf')
   
    while left <= right:
        if cubes[left] >= cubes[right]:
            current_pick = cubes[left]
            left += 1
        else:
            current_pick = cubes[right]
            right -= 1
        if current_pick > last_cube:
            return "No"      
        last_cube = current_pick     
    return "Yes"
if __name__ == '__main__':
    t = int(input()) 
    for _ in range(t):
        n = int(input()) 
        cubes = list(map(int, input().split()))
        print(can_stack(cubes))
