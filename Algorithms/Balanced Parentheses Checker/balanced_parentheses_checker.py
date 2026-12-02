def is_balanced(s):
    stack = []
    parentheses = {'(': ')', '{': '}', '[': ']'}
    for char in s:
        if char in parentheses:
            stack.append(char)
        elif char in parentheses.values():
            if not stack or parentheses[stack.pop()] != char:
                return False
    return len(stack) == 0