from enum import Enum
from typing import Callable
import math

TokenType = Enum('TokenType', [
    ('NUM', 0),
    ('LPAREN', 1),
    ('RPAREN', 2),
    ('UNARY', 3),
    ('BINARY', 4)
])

unary_fn = {
    'sqrt': lambda x: math.sqrt(x),
    'log': lambda x: math.log2(x),
    'sin': lambda x: math.sin(x),
    'cos': lambda x: math.cos(x) 
}

binary_fn = {
    '+': lambda l, r: l + r,
    '-': lambda l, r: l - r,
    '*': lambda l, r: l * r,
    '/': lambda l, r: l / r
}

class Token:
    ttype: TokenType
    value: float | Callable

    def __init__(self, ttype: TokenType, value = 0.0):
        self.ttype = ttype
        self.value = value

def read_token(inp: str) -> (int, Token):
    if inp[0] == '(':
        return (1, Token(TokenType.LPAREN))
    if inp[0] == ')':
        return (1, Token(TokenType.RPAREN))

    if inp[0].isdigit():
        val = float(inp[0])
        pos = 1
        decimal = 0
        while pos < len(inp):
            c = inp[pos]
            if ((c < '0' or c > '9') and (c != '.' or decimal > 0)):
                break
            
            if (c == '.' and decimal == 0):
                decimal = 1
                pos += 1
                continue

            if (decimal > 0):
                val += float(c) * (10 ** (-decimal))
                decimal += 1
            else:
                val = 10 * val + float(c)

            pos += 1
        return (pos, Token(TokenType.NUM, val))

    for operator, val in binary_fn.items():
        if inp[0] == operator:
            return (1, Token(TokenType.BINARY, val));

    for fn_name, val in unary_fn.items():
        if inp.startswith(fn_name):
            return (len(fn_name), Token(TokenType.UNARY, val))

    return (0, None)
