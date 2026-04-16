def evaluate_postfix(exp):
    stack = []

    for ch in exp:

        # If operand → push to stack
        if ch.isdigit():
            stack.append(int(ch))

        # If operator → pop two elements
        else:
            right = stack.pop()
            left = stack.pop()

            if ch == '+':
                stack.append(left + right)
            elif ch == '-':
                stack.append(left - right)
            elif ch == '*':
                stack.append(left * right)
            elif ch == '/':
                stack.append(left // right)

    return stack[0]


# Test
print(evaluate_postfix("23*5+"))