#!/usr/bin/env python3

def find_the_redheads(new_dict):
    def red(red_hair):
        if new_dict[red_hair] == "red":
            return True
        else:
            return False
    final_dict = filter(red, new_dict.keys())
    final_dict = list(final_dict)
    return final_dict




família_dupont = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}

print(find_the_redheads(família_dupont))