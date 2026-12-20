# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_positive_int(prompt):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input! Please enter a whole number.")
            continue
        if value <= 0:
            print("  Number must be positive.")
            continue
        return value


def prime_factors(n):
    factors = []
    d = 2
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
    return sum(int(d) ** power for d in digits) == n


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b               # modulus operator
    return a


def lcm(a, b):
    return (a * b) // gcd(a, b)       # multiplication & floor division


def pyramid(rows):
    for i in range(1, rows + 1):                  # outer loop: rows
        line = " " * (rows - i)
        for j in range(1, i + 1):                 # inner loop: numbers
            line += str(j) + " "
        print(line)


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Future option - coming soon)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("  Invalid choice, try again.")
            continue                              # re-prompt on invalid choice

        if choice == "0":
            print("Goodbye!")
            break                                 # exit the menu

        if choice == "1":
            n = read_positive_int("Enter a number: ")
            print(f"Prime factors of {n}: {prime_factors(n)}")
            print(f"{n} is {'a PRIME' if is_prime(n) else 'NOT a prime'} number.")
        elif choice == "2":
            n = read_positive_int("Enter a number: ")
            print(f"{n} is {'an' if is_armstrong(n) else 'NOT an'} Armstrong number.")
            print(f"{n} is {'a' if is_palindrome(n) else 'NOT a'} Palindrome.")
        elif choice == "3":
            a = read_positive_int("Enter first number: ")
            b = read_positive_int("Enter second number: ")
            print(f"GCD({a}, {b}) = {gcd(a, b)}")
            print(f"LCM({a}, {b}) = {lcm(a, b)}")
        elif choice == "4":
            rows = read_positive_int("Enter number of rows: ")
            pyramid(rows)
        elif choice == "5":
            pass                                  # placeholder for a future option
            print("  This option is reserved for future use.")


if __name__ == "__main__":
    main()
