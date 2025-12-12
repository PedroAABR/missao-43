#!/usr/bin/env python3

import sys


if not len(sys.argv) > 1:
    print("none")
else:
    word = 1
    while word < (len(sys.argv)):
        if not sys.argv[word].endswith("ism"):
            print(sys.argv[word] + "ism")
        word = word + 1




        