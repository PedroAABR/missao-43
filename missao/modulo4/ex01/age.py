#!/usr/bin/env python3

try:
    idade = int(input("Por favor, me diga sua idade: "))

    i = 10

    print("Você tem atualmente", idade ,"anos de idade")

    while i < 31:
        print("Em", i,"anos, você terá", i+idade, "anos de idade.")
        i = i +10
except ValueError:
    print("Erro")