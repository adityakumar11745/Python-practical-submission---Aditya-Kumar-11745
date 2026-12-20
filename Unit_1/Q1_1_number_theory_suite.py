# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 1 - Python Fundamentals, Strings & Tuples
# Question   : 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, minimum=1):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    return n > 1 and prime_factors(n) == [n]


def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return n == sum(int(d) ** power for d in digits)


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b               # Euclid's algorithm using % operator
    return a


def option_prime():
    n = read_int("Enter a number (>=2): ", 2)
    print(f"  Prime factors of {n}: {' x '.join(map(str, prime_factors(n)))}")
    print(f"  {n} is {'a PRIME' if is_prime(n) else 'NOT a prime'} number.")


def option_arm_pal():
    n = read_int("Enter a number: ", 0)
    print(f"  Armstrong : {'Yes' if is_armstrong(n) else 'No'}")
    print(f"  Palindrome: {'Yes' if is_palindrome(n) else 'No'}")


def option_gcd_lcm():
    a = read_int("Enter first number : ")
    b = read_int("Enter second number: ")
    g = gcd(a, b)
    l = (a * b) // g                  # arithmetic operators
    print(f"  GCD({a}, {b}) = {g}")
    print(f"  LCM({a}, {b}) = {l}")


def option_pyramid():
    rows = read_int("Number of rows: ")
    for i in range(1, rows + 1):                 # nested loops
        line = ""
        for _ in range(rows - i):
            line += "  "
        for j in range(1, i + 1):
            line += f"{j:<2}"
        for j in range(i - 1, 0, -1):
            line += f"{j:<2}"
        print(line)


def main():
    print("=" * 45)
    print("   NUMBER THEORY & PATTERN SUITE")
    print("=" * 45)
    while True:
        print("\n1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("  Invalid choice! Try again.")
            continue                              # re-prompt
        if choice == "0":
            print("Goodbye!")
            break                                 # exit
        elif choice == "1":
            option_prime()
        elif choice == "2":
            option_arm_pal()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        elif choice == "5":
            pass                                  # placeholder for future option
            print("  Coming soon...")


if __name__ == "__main__":
    main()
