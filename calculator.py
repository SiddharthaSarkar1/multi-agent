#!/usr/bin/env python3
"""
CLI Calculator - Supports Addition and Subtraction.
Usage: Run `python calculator.py` and follow prompts.
"""

def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Subtract two numbers."""
    return a - b

def calculate(operand1: float, operator: str, operand2: float) -> float:
    """
    Perform calculation based on operator.
    Supported operators: '+', '-'.
    """
    operations = {
        '+': add,
        '-': subtract,
    }
    if operator not in operations:
        raise ValueError(f"Unsupported operator: '{operator}'. Use '+' or '-'.")
    return operations[operator](operand1, operand2)

def get_user_input() -> tuple[float, str, float]:
    """
    Prompt user for input and validate it.
    Returns: (operand1, operator, operand2)
    """
    while True:
        try:
            print("\nEnter calculation (e.g., '5 + 3'):")
            user_input = input("> ").strip()
            if not user_input:
                raise ValueError("Empty input. Try again.")

            parts = user_input.split()
            if len(parts) != 3:
                raise ValueError("Invalid format. Expected: 'num operator num'.")

            operand1 = float(parts[0])
            operator = parts[1]
            operand2 = float(parts[2])

            return operand1, operator, operand2

        except ValueError as e:
            print(f"Error: {e}")

def main() -> None:
    """Run the interactive calculator."""
    print("=== CLI Calculator (Add/Subtract) ===")
    while True:
        try:
            operand1, operator, operand2 = get_user_input()
            result = calculate(operand1, operator, operand2)
            print(f"Result: {result}\n")

            # Ask to continue or exit
            choice = input("Calculate again? (y/n): ").strip().lower()
            if choice != 'y':
                print("Goodbye!")
                break

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")
            break

if __name__ == "__main__":
    main()