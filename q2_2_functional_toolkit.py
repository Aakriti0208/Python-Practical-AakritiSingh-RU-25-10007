# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 2 | Question: 2.2
ops_count = 0      # global scope tracker

def track():
    global ops_count
    ops_count += 1

# (a) Recursion
def fib(n):
    track()
    return n if n < 2 else fib(n - 1) + fib(n - 2)

def fact(n):
    track()
    return 1 if n <= 1 else n * fact(n - 1)

def rsum(lst):
    track()
    return 0 if not lst else lst[0] + rsum(lst[1:])

def bsearch(lst, key, lo=0, hi=None):
    track()
    if hi is None:
        hi = len(lst) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if lst[mid] == key:
        return mid
    if lst[mid] < key:
        return bsearch(lst, key, mid + 1, hi)
    return bsearch(lst, key, lo, mid - 1)

# (b) Default / keyword args and scope
def greet(name, greeting="Hello", punct="!"):
    track()
    local_msg = f"{greeting}, {name}{punct}"     # local scope
    return local_msg

# (c) Functional pipeline
def pipeline(data, discount=10):
    track()
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    return cleaned, evens, discounted, squared

def read_list(prompt="Enter numbers separated by spaces: "):
    return [float(x) if "." in x else int(x) for x in input(prompt).split()]

while True:
    print("\n1.Fibonacci  2.Factorial  3.List sum  4.Binary search")
    print("5.Default/keyword args demo  6.Data pipeline  7.Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            n = int(input("n: ")); print("Fibonacci:", [fib(i) for i in range(n)])
        elif ch == "2":
            print("Factorial:", fact(int(input("n: "))))
        elif ch == "3":
            print("Sum:", rsum(read_list()))
        elif ch == "4":
            lst = sorted(read_list()); k = int(input("Key: "))
            idx = bsearch(lst, k); print("Sorted:", lst, "| Index:", idx)
        elif ch == "5":
            print(greet("Asha"))
            print(greet("Ravi", "Namaste"))
            print(greet(punct="?", name="Meera", greeting="Hi"))
        elif ch == "6":
            c, e, d, s = pipeline(read_list())
            print("Non-negative:", c, "\nEvens:", e, "\n10% discounted:", d, "\nSquared:", s)
        elif ch == "7":
            break
        else:
            print("Invalid choice."); continue
    except ValueError:
        print("Invalid input.")
    print("Total operations executed so far:", ops_count)
print("Final operation count:", ops_count)
