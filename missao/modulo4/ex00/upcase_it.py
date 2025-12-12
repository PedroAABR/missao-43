#!/usr/bin/env python3

try:
    txt = input("Me de uma palava: ")

    txt = txt.upper()
    print(txt)
except ValueError:
    print("Erro")