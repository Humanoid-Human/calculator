from token import Token, TokenType, read_token

def push(stack: List, t: Token):
    if t.ttype == TokenType.RPAREN:
        assert len(stack) > 1 \
            and stack[-1].ttype == TokenType.NUM \
            and stack[-2].ttype == TokenType.LPAREN, \
            'incomplete expression'

        val = stack.pop()
        stack.pop()
        push(stack, val)
        return
    
    if t.ttype == TokenType.NUM and len(stack) != 0:
        if stack[-1].ttype == TokenType.UNARY:
            t.value = stack.pop().value(t.value)
            push(stack, t)
            return
        elif stack[-1].ttype == TokenType.BINARY:
            fn = stack.pop().value
            t.value = fn(stack.pop().value, t.value)
            push(stack, t)
            return

    stack.append(t)

def parse(inp: str) -> float:
    stack = []
    while len(inp) != 0:
        inp = inp.lstrip()
        consumed, token = read_token(inp)
        assert token, 'failed to read token'
        inp = inp[consumed:]
        push(stack, token)

    assert len(stack) == 1 and stack[0].ttype == TokenType.NUM, \
        'incomplete expression'

    return stack[0].value
