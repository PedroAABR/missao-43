#!/usr/bin/env python3

import sys 

if len(sys.argv) != 2:
    print("none")
else: 
    parametro = input("Qual e o paramentro? ")
    if sys.argv[1] == parametro:
        print("Good Job!")
    else:
        print("Nope, sorry...")