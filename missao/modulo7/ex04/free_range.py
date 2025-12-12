#!/usr/bin/env python3

import sys

if len(sys.argv[1:]) != 2:
    print("none")
else:
    number1 = int(sys.argv[1])
    number2 = int(sys.argv[2])
    numbers_total = []

    if number1 > number2:
        print("none")
    else:
        while number1 <= number2:
            
            numbers_total.append(number1)
            number1 = number1 + 1
        print(numbers_total)
         