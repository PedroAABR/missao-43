#!/usr/bin/env python3

import sys

argumentos = len(sys.argv[1:])

if argumentos != 1:
    print("none")
else:
    argumentos_palavras = sys.argv[1]
    print(argumentos_palavras.lower())