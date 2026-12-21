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
<<<<<<< HEAD
def main():
    if len(sys.argv) != 4:
        print("<Usage: python calculator.py <operation> <a> <b>")
        return
    
    operation = sys.argv[1]
=======


OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def main():
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <operation> <a> <b>")
        sys.exit(1)

    operation = sys.argv[1]
    if operation not in OPERATIONS:
        print(f"Unknown operation: {operation}")
        print("Supported operations: " + " ".join(OPERATIONS))
        sys.exit(1)

>>>>>>> e12177ab1571578959112ed6de02b98f3621af9a
    try:
        a = float(sys.argv[2])
        b = float(sys.argv[3])
    except ValueError:
<<<<<<< HEAD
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
=======
        print("Error: a and b must be numbers")
        sys.exit(1)

    try:
        print(OPERATIONS[operation](a, b))
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
>>>>>>> e12177ab1571578959112ed6de02b98f3621af9a
