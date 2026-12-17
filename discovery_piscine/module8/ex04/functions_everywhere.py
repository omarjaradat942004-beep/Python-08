#!/usr/bin/python3

import sys

if (len(sys.argv) == 1):
    print("none")

    

def shrink(arg: str) -> None:
    print(arg[0:8])

def enlarge(arg: str) -> None:
    length = len(arg)
    z_s = ""
    for index in range(length, 8):
        z_s += "Z"
    print(arg + z_s)


for para in sys.argv[1:]:
    if (len(para) == 8):
        print(para)

    elif (len(para) > 8):
         shrink(para)

    elif (len(para) < 8):
        enlarge(para)
        

