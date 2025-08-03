def add(x, y):       return x + y
def subtract(x, y):  return x - y
def multiply(x, y):  return x * y
def divide(x, y):
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return x / y

def get_number(prompt):
    """Prompt the user and return a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❗ Invalid number. Please enter a valid numeric value.")

def get_operation(prompt="Enter operation (+, -, *, /): "):
    """Prompt the user for one of the four basic operators."""
    valid_ops = { "+": add, "-": subtract, "*": multiply, "/": divide }
    while True:
        op = input(prompt).strip()
        if op in valid_ops:
            return op, valid_ops[op]
        print("❗ Invalid operation. Choose from +, -, *, /. ")

def main():
    print("=== Simple Calculator ===")
    while True:
        op_symbol, op_func = get_operation()

        n1 = get_number("Enter the first number: ")
        n2 = get_number("Enter the second number: ")

        try:
            result = op_func(n1, n2)
        except ZeroDivisionError as e:
            print("Error:", e)
        else:
            print(f"Result: {n1} {op_symbol} {n2} = {result}")

        again = input("Do you want another calculation? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            break

    print("Goodbye!")

if __name__ == "__main__":
    main()
