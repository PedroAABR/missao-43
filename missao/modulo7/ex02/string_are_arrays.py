#!/usr/bin/env python3

import sys
import re

result = ""

if len(sys.argv) == 1:
    print("none")
else:
    if "z" in sys.argv[1]:
        for item in sys.argv[1]:
            letras = re.findall("z", item)
            for letra in letras:
                result = result + letra
    elif result != "z":
        print("none")
    if "z" in result:
        print(result)
    