from parse import parse

while 1:
    inp = input("> ")
    if inp.startswith('q'):
        exit(0)
    print(parse(inp))
