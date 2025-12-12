#!/usr/bin/env python3

import math

try:
    number = float(input("Insira um numero: "))

    print(math.ceil(number))
except ValueError:
    print("Erro")

