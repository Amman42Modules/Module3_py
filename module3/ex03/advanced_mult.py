#!/usr/bin/env python3

i = 0
j = 0
while i <= 10:
    print ("Table of", i, ": ", end =" ")
    while j <= 10:
        print(i*j, end=" ")
        j = j+1
    print()
    j = 0
    i = i+1