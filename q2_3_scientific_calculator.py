# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(op, a, b=None):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b                      # may raise ZeroDivisionError
    if op == "pow": return math.pow(a, b)           # may raise OverflowError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a)              # ValueError if a <= 0
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation")

UNARY = {"sqrt", "log", "sin", "cos", "tan"}
print("Operations: + - * / pow sqrt log sin cos tan (angles in degrees) | 'history' | 'quit'")

while True:
    op = input("\nOperation: ").strip().lower()
    if op == "quit":
        break
    if op == "history":
        for i, h in enumerate(history, 1):
            print(f"{i}. {h}")
        continue
    ok = False
    try:
        a = float(input("First number: "))
        b = None if op in UNARY else float(input("Second number: "))
        result = calculate(op, a, b)
    except ValueError as e:
        print("Value error:", e)
    except ZeroDivisionError:
        print("Error: division by zero")
    except OverflowError:
        print("Error: result too large")
    except NegativeSqrtError as e:
        print("Custom error:", e)
    else:
        print("Result:", result)
        history.append({"op": op, "a": a, "b": b, "result": result})
        ok = True
    finally:
        print(f"[AUDIT] last attempt {'succeeded' if ok else 'failed'} | valid calculations so far: {len(history)}")
