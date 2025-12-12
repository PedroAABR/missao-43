#!/usr/bin/env python3

try:
    number = float(input("Me dê um número: "))

    if number % 1 == 0:
        print("Este número é um inteiro.")
    else:
        print("Este número é um decimal.")
except ValueError:
    print("Error")


