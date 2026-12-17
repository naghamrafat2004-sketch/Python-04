#!/usr/bin/env python3

raw = input("Give me a number: ")
num = float(raw)

if num.is_integer():
    print("This number is an integer.")
else:
    print("This number is a decimal.")