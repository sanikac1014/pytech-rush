import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if y == 1:
        print("o" if x == 1 else "o" + "-" * (x - 2) + "o")
        return

    if x == 1:
        for i in range(y):
            print("o" if i == 0 or i == y - 1 else "|")
        return

    print("o" + "-" * (x - 2) + "o")
    for _ in range(y - 2):
        print("|" + " " * (x - 2) + "|")
    print("o" + "-" * (x - 2) + "o")

rush(1, 1)
rush(1,5)
rush(4,4)
