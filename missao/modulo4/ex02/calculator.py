#!/usr/bin/env python3

try:
    a = int(input("Me dê o primeiro número: "))
    b = int(input("Me dê o segundo número: ")) 

    print("Obrigado!")

    soma = a + b 
    sub = a - b
    div = int(a/b)
    mult = a * b

    print("{} + {} = {}".format(a,b,soma))
    print("{} - {} = {}".format(a,b,sub))
    print("{} / {} = {}".format(a,b,div))
    print("{} * {} = {}".format(a,b,mult))
except ValueError:
    print("Erro")



