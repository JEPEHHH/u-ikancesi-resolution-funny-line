#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line"""

import os

# Resolution: "I will stop procrastinating" - broken by building this entry at the last minute
# 157 characters
line = "Resolution: stop procrastinating. I broke it by spending all of 2026 building a program to enter a procrastination contest on the deadline day."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)

print(f"Wrote {len(line)} chars to /output/entry.txt")
