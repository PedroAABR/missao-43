#!/usr/bin/env python3

def greetings(a=""):
    if a == "":
        print("Hello, noble stranger.")
    elif "str" in str(type(a)):
        print("Hello, " + a)
    else:
        print("Error! It was not a name.")

    

greetings('Alexandra')
greetings('Wil')
greetings()
greetings(42)