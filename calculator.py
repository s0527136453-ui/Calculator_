import sys


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
def main():
    if len(sys.argv) != 4:
        print("<Usage: python calculator.py <operation> <a> <b>")
        return
    
    operation = sys.argv[1]
    try:
        a = float(sys.argv[2])
        b = float(sys.argv[3])
    except ValueError:
        print("Error: a, b must be number type")
        return
    if operation == "add":
        print(add(a, b))
    elif operation == "subtract":
        print(subtract(a, b))
    elif operation == "multiply":
        print(multiply(a, b))
    elif operation == "divide":
        print(divide(a, b))
       

if __name__ == '__main__':
  main()