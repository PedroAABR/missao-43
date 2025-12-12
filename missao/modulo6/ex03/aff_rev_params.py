#!/usr/bin/env python3

import sys

tam = len(sys.argv[1:])

if tam < 1:
    print("none")
else:
    numb_revers = sys.argv[1:][::-1]
    index = 0

    while index < len(numb_revers):
        print(numb_revers[index])
        index += 1