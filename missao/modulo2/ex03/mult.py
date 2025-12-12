#!/usr/bin/env python3

num1 = float(input("Insira o primeiro numero: "))
num2 = float(input("Insira o segundo numero: "))

num3 = num1 * num2

if num3 > 0:
    print(int(num1), "x", int(num2), "=", int(num3),"\nO resultado é positivo")
elif num3 < 0:
    print(int(num1), "x", int(num2), "=", int(num3),"\nO resultado é negativo")
else:
    print(int(num3), "\nO resultado é positivo e negativo")
