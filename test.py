import math, calc

tests = [
    ("3", 3.0),
    ("(7)", 7.0),
    ("1 + 2", 3.0),
    ("4 * 9", 36.0),
    ("10 / 4", 2.5),
    ("10 + (4 / 2) * (2 + 2)", 48.0),
    ("10 + ((4 / 2) * (2 + 2))", 18.0),
    ("log5", math.log2(5)),
    ("sin12", math.sin(12)),
    ("cos5", math.cos(5)),
    ("sqrt5", math.sqrt(5)),
    ("3.0", 3.0),
    ("3.425", 3.425)
]

passed = 0

for inp, expect in tests:
    val = calc.calc(inp)
    if val == expect:
        passed += 1
    else:
        print(f"test failed: {inp}")
        print(f"expected {expect}, got {val}")
    

print(f"{passed}/{len(tests)} tests passed")

exit(passed != len(tests))
