import re
t = int(raw_input())
for _ in range(t):
    try:
        re.compile(raw_input())
        print "True"
    except re.error:
        print "False"
