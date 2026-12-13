#!/usr/bin/env python3
import os
import sys

def main():
    line = "Cold lasagna corner — 'the cheese pull is worth it, Mike' — Mike gets blamed, but the light knows the fork remembers what the mouth forgets."
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except PermissionError:
        output_dir = "./output"
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()