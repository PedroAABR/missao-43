#!/usr/bin/env python3

table=int(input("Insira um numero: \n"))

for i in range(0,10):
    r = i * table
    print("{} x {} = {}".format(table, i, r))
    i = i+1 