from calc import calc

while 1:
    inp = input("> ")
    if inp.startswith('q'):
        exit(0)
    print(calc(inp))
