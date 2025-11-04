def is_operator(c):
    return c in ['+', '-', '*', '/']

def precedence(op):
    if op in ('*', '/'):
        return 2
    elif op in ('+', '-'):
        return 1
    return 0

def infix_to_postfix(expression):
    stack = []
    output = []
    for token in expression:
        if token.isalnum(): 
            output.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()
        elif is_operator(token):
            while stack and precedence(stack[-1]) >= precedence(token):
                output.append(stack.pop())
            stack.append(token)
    while stack:
        output.append(stack.pop())
    return output

def generate_assembly(postfix):
    reg_count = 1
    assembly = []
    stack = []

    for token in postfix:
        if token.isalnum():  
            stack.append(token)
        elif is_operator(token):
            op2 = stack.pop()
            op1 = stack.pop()
            r = f"R{reg_count}"
            reg_count += 1

            if token == '+':
                assembly.append(f"MOV {r}, {op1}")
                assembly.append(f"ADD {r}, {op2}")
            elif token == '-':
                assembly.append(f"MOV {r}, {op1}")
                assembly.append(f"SUB {r}, {op2}")
            elif token == '*':
                assembly.append(f"MOV {r}, {op1}")
                assembly.append(f"MUL {r}, {op2}")
            elif token == '/':
                assembly.append(f"MOV {r}, {op1}")
                assembly.append(f"DIV {r}, {op2}")

            stack.append(r)

    return assembly

expr = input("Enter the expression (e.g., a = b + c * d): ")
if '=' in expr:
    var, exp = expr.split('=')
    var = var.strip()
    exp = exp.strip().replace(" ", "")
else:
    var = None
    exp = expr.strip().replace(" ", "")

postfix = infix_to_postfix(exp)
asm = generate_assembly(postfix)

print("\n--- Generated Assembly Instructions ---")
for line in asm:
    print(line)

if var:
    print(f"MOV {var}, {asm[-1].split(',')[0]}") 
