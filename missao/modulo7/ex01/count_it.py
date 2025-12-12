#!/usr/bin/env python3

import sys

arguments = len(sys.argv)

if len(sys.argv) == 1:
    print("none")
else:
    print(f"parameters: {arguments-1}")

    for numbers in range(1, arguments):
        print(f"{sys.argv[numbers]}: {len(sys.argv[numbers])}")