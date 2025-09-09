def calculate(n1, n2, op):
    if op == '+':
        return n1 + n2
    elif op == '-':
        return n1 - n2
    elif op == '*':
        return n1 * n2
    elif op == '/':
        if n2 == 0:
            return "Error: Cannot divide by zero!"
        return n1 / n2
    elif op == '^' or op == '**':
        return n1 ** n2
    else:
        return "Invalid operator! Use +, -, *, /, or ^"

# Example usage:
number1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /, ^): ")
number2 = float(input("Enter second number: "))

result = calculate(number1, number2, operator)
print(f"{number1} {operator} {number2} = {result}")