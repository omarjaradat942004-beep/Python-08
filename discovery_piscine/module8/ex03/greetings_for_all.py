#!/usr/bin/python3


def greetings(name: str = "noble stranger") -> None:
    if (isinstance(name, str)):
        print(f"Hello, {name}.")
    else:
        print("Error! It was not a name.")

greetings('Alexandra')
greetings('Wil')
greetings()
greetings(42)