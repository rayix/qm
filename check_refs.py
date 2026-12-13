# -*- coding: utf-8 -*-
import re, os
base = r"C:/Users/Administrator/.cline/data/workspaces/chat/quantum-mechanics-tutorial"
h = open(base + "/tutorial.html", encoding="utf-8").read()
imgs = re.findall(r'<img src="images/([A-Za-z_]+)\.png"', h)
print("img count:", len(imgs))
print(sorted(set(imgs)))
files = set(os.listdir(base + "/images"))
missing = [n for n in imgs if n + ".png" not in files]
print("referenced but file missing:", missing)