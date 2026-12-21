import sys


def add(a, b):
    return float(a) + float(b)


def subtract(a, b):
    return float(a) - float(b)


def multiply(a, b):
    return float(a) * float(b)


def divide(a, b):
    """מחלק a ב-b. זורק ValueError על חלוקה באפס."""
    if float(b) == 0:
        raise ValueError("Cannot divide by zero")
    return float(a) / float(b)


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

    try:
        a = float(sys.argv[2])
        b = float(sys.argv[3])
    except ValueError:
        print("Error: a and b must be numbers")
        sys.exit(1)

    try:
        print(OPERATIONS[operation](a, b))
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()