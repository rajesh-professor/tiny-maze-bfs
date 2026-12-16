import glob
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
for argv in glob.glob("/input/*"):
    sys.stdout = open(argv.replace("in", "out"), "a")
    for line in re.findall(r"\n\D+", open(argv).read()):
        width = line.find("\n", 1)
        dist = defaultdict(int, enumerate(map("S#\n".find, line)))
        queue = deque([line.find("S")])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node + width, node - width:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find("E")])
