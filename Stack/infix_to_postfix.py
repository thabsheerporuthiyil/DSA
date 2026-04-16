def infix_to_postfix(exp):
    stack = []
    result = []
    precedence = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}

    for ch in exp:
        # If operand → add to result
        if ch.isalnum():
            result.append(ch)

        # If '(' → push
        elif ch == "(":
            stack.append(ch)

        # If ')' → pop until '('
        elif ch == ")":
            while stack and stack[-1] != "(":
                result.append(stack.pop())
            stack.pop()

        # If character is an operator (+, -, *, /, ^)
        else:
            while (stack and stack[-1] != "(" and
                   precedence[stack[-1]] >= precedence[ch]):
                result.append(stack.pop())
            stack.append(ch)
    while stack:
        result.append(stack.pop())
    return "".join(result)


print(infix_to_postfix("A+B*C"))
