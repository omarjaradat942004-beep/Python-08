#!/usr/bin/python3

import sys

if (len(sys.argv) == 1):
    print("none")


def downcase_it(string: str) -> str:
    return(string.lower())


for para in sys.argv[1:]:
    print(downcase_it(para))
