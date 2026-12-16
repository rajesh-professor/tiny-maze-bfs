import glob
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
for argv in glob.glob("/input/*"):
    for line in re.findall(r"\n\D+", open(argv).read()):
        dist = list(map("S#\n".find, line)) + [0] * line.find("\n", 1)
        queue = deque([line.find("S")])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node + line.find("\n", 1), node - line.find("\n", 1):
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find("E")], file=open(argv.replace("in", "out"), "a"))
