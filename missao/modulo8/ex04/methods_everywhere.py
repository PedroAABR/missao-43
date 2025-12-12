#!/usr/bin/env python3

import sys

def shrink(a):
    print(a[0:8])

def enlarge(a):
    last_string = ""
    mid_string = len(a)

    for element in a:
        last_string = last_string + element
    while mid_string < 8:
        last_string = last_string + "Z"
        mid_string = mid_string + 1

    print(last_string)

if len(sys.argv) < 2:
    print("none")
else:
    for element in sys.argv[1:]:
        if len(element) > 8:
            shrink(element)
        elif len(element) == 8:
            print(element)
        else:
            enlarge(element)