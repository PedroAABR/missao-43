#!/usr/bin/env python3

def array_de_nomes(newdict):
    complet_dict = []
    for k,v in newdict.items():
        complet_dict.append(k.capitalize() + " " + v.capitalize())
    return complet_dict



pessoas = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_de_nomes(pessoas))
