#!/usr/bin/env python3

original_array = [2, 8, 9, 48, 8, 22, -12, 2]

print("Original array: ",original_array)

i = 0

while i < 8:
    original_array[i] = original_array[i] + 2
    i = i + 1

print("New array: ", original_array)