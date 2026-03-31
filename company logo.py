from collections import Counter
import math
import os
import random
import re
import sys
if __name__ == '__main__':
    s = input()
    counts = Counter(s)
    sorted_items = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    for i in range(3):
        char, count = sorted_items[i]
        print(f"{char} {count}")