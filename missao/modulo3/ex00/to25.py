#!/usr/bin/env python3

num = int(input("Insira um numero menor que 25:  \n"))

if num > 25:
    print("Erro")
else:
    while num < 26:
        print("Dentro do loop, minha variavel e", num)
        num += 1