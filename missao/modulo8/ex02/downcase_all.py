#!/usr/bin/env python3

import sys

def downcase_it():
    if len(sys.argv) == 1:
        print("none")
    else:
        i = 1
        while i < len(sys.argv):
            txt = sys.argv[i]
            print(txt.lower())
            i = i + 1

downcase_it()