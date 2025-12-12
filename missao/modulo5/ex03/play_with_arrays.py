#!/usr/bin/env python3
original_array = [2, 8, 9, 48, 8, 22, -12, 2]

mid_array = []

new_array = []

print("Original array: ",original_array)

i = 0

while i < len(original_array): 
    original_array[i] = original_array[i] + 2
    if original_array[i] > 5:
        mid_array.append(original_array[i])
        new_array = set(mid_array)
    i = i + 1


print("New array: ", new_array)