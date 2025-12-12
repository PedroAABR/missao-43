#!/usr/bin/env python3


# def ord_date(item):
#     return item[1]["date_of_birth"]

def famous_births(a):
    listas = list(a.values())
    i = 0
    while i < len(listas):
        apelido = listas[i]
        date = apelido['date_of_birth']
        name = apelido['name']
        print(f"{name} is a great scientist born in {date}")
        i += 1


# def famous_births(a):
#     for date in sorted(a.items(), key=ord_date):
#         print(date[1]["name"] + " is a great scientist born in "+ date[1]["date_of_birth"] + " .")



women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}

famous_births(women_scientists)



# Ada Lovelace is a great scientist born in 1815.
# Lise Meitner is a great scientist born in 1878.
# Cecila Payne is a great scientist born in 1900.
# Grace Hopper is a great scientist born in 1906.



# a = ("b", "g", "a", "d", "f", "c", "h", "e")
# x = sorted(a)
# print(x)