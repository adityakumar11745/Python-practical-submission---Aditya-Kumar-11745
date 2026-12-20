# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 2 - Collections, Modules & Functions
# Question   : 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0          # global variable tracking total operations


def track():
    global operations_count   # global scope demonstration
    operations_count += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"      # local scope
    return local_msg


def scope_demo():
    x = "local x"
    track()
    print("  Inside function :", x)
    print("  Global op count :", operations_count)


# ---------- (c) Functional pipeline ----------
def pipeline(data, discount_pct=10):
    track()
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount_pct / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    return cleaned, evens, discounted, squared


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Enter a valid integer.")


def get_list(prompt):
    while True:
        try:
            return [float(x) if "." in x else int(x) for x in input(prompt).replace(",", " ").split()]
        except ValueError:
            print("  Enter numbers separated by spaces.")


def main():
    while True:
        print("\n===== FUNCTIONAL & RECURSIVE TOOLKIT =====")
        print("1. Recursive functions (Fibonacci / Factorial / Sum / Binary search)")
        print("2. Default / keyword arguments & scope")
        print("3. Lambda - filter - map pipeline")
        print("4. Show total operations executed")
        print("0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            n = get_int("n for Fibonacci (<=25) & Factorial: ")
            if n < 0 or n > 25:
                print("  Use 0..25")
                continue
            print("  Fibonacci series:", [fibonacci(i) for i in range(n + 1)])
            print(f"  {n}! = {factorial(n)}")
            lst = get_list("List for recursive sum: ")
            print("  Recursive sum =", list_sum(lst))
            srt = sorted(lst)
            t = get_int("Target for binary search on sorted list: ")
            idx = binary_search(srt, t)
            print("  Sorted list:", srt)
            print("  Found at index", idx if idx != -1 else "- (not found)")
        elif ch == "2":
            print(" ", greet("Aditya"))
            print(" ", greet("Aditya", "Namaste"))
            print(" ", greet(punctuation="...", name="Aditya", greeting="Hi"))   # keyword args
            scope_demo()
        elif ch == "3":
            data = get_list("Enter numbers (can include negatives): ")
            c, e, d, s = pipeline(data)
            print("  Cleaned (no negatives):", c)
            print("  Evens                 :", e)
            print("  10% discounted        :", d)
            print("  Squared               :", s)
        elif ch == "4":
            print("  Total operations executed so far:", operations_count)
        elif ch == "0":
            print("Done. Total operations:", operations_count)
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
