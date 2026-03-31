import time

def calculate(operation, a, b):
    try:
        a = float(a)
        b = float(b)
        if operation == '+':
            return a + b
        elif operation == '-':
            return a - b
        elif operation == '*':
            return a * b
        elif operation == '/':
            if b == 0:
                return "Error: Division by zero"
            return a / b
        else:
            return "Invalid operation"
    except ValueError:
        return "Invalid input"

def manual_input():
    print("Manual Calculator (type 'q' to quit)")
    while True:
        a = input("Enter first number: ")
        if a.lower() == 'q':
            break

        op = input("Enter operation (+, -, *, /): ")
        if op.lower() == 'q':
            break

        b = input("Enter second number: ")
        if b.lower() == 'q':
            break

        start = time.perf_counter()
        result = calculate(op, a, b)
        end = time.perf_counter()

        elapsed = end - start
        print(f"({a} {op} {b}) = {result}")
        print(f"Time: {elapsed:.8f} seconds\n")

if __name__ == "__main__":
    manual_input()
