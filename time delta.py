import sys
from datetime import datetime
def solve():
    t = int(sys.stdin.readline().strip())
    time_format = "%a %d %b %Y %H:%M:%S %z"    
    for _ in range(t):
        t1 = sys.stdin.readline().strip()
        t2 = sys.stdin.readline().strip()
        dt1 = datetime.strptime(t1, time_format)
        dt2 = datetime.strptime(t2, time_format)
        diff = int(abs((dt1 - dt2).total_seconds()))
        print(diff)
if __name__ == "__main__":
    solve()
