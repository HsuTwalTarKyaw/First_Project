import threading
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

def thread_task(a, op, b, index):
    start = time.perf_counter()
    result = calculate(op, a, b)
    end = time.perf_counter()
    elapsed = end - start
    print(f"Thread-{index}: ({a} {op} {b}) = {result} | Time: {elapsed:.8f} seconds")

def multi_threaded_calculator():
    print("Multi-threaded Calculator")
    print("Type 'q' anytime to quit inputting calculations.")
    
    threads = []
    count = 1
    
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

        # Start a thread for each calculation
        t = threading.Thread(target=thread_task, args=(a, op, b, count))
        threads.append(t)
        t.start()

        count += 1

    # Wait for all threads to finish
    for t in threads:
        t.join()
    
    print("All calculations done!")

if __name__ == "__main__":
    multi_threaded_calculator()
