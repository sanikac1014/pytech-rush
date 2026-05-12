import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if y == 1:
        print("*" * x)
        return

    if x == 1:
        for _ in range(y):
            print("*")
        return

    print("/" + "*" * (x - 2) + "\\")
    for _ in range(y - 2):
        print("*" + " " * (x - 2) + "*")
    print("\\" + "*" * (x - 2) + "/")

rush(5, 3)
rush(5, 1)
rush(1, 5)
rush(1, 1)  
rush(0, 5)
rush(4, 4)