# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0          # global variable tracking total operations


def track():
    global operations_count   # modifying a global from local scope
    operations_count += 1


def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low, high):
    track()
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


def greet(name, greeting="Hello", punctuation="!"):
    track()
    return f"{greeting}, {name}{punctuation}"


def scope_demo():
    x = "local x"
    print("  Inside function :", x)
    print("  Global op count :", operations_count)


def read_list(prompt):
    return [int(v) for v in input(prompt).split()]


def pipeline():
    data = read_list("Enter integers separated by spaces: ")
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    print("  Original          :", data)
    print("  Negatives removed :", cleaned)
    print("  Even numbers      :", evens)
    print("  10% discounted    :", discounted)
    print("  Squared           :", squared)


def main():
    while True:
        print("\n1.Fibonacci 2.Factorial 3.List sum 4.Binary search "
              "5.Args & scope demo 6.Lambda pipeline 0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                n = int(input("n: "))
                print("  Series:", [fibonacci(i) for i in range(n)])
            elif ch == "2":
                n = int(input("n: "))
                print(f"  {n}! =", factorial(n))
            elif ch == "3":
                print("  Sum =", list_sum(read_list("List: ")))
            elif ch == "4":
                lst = sorted(read_list("List: "))
                t = int(input("Target: "))
                pos = binary_search(lst, t, 0, len(lst) - 1)
                print("  Sorted list:", lst)
                print("  Found at index", pos if pos != -1 else "-- NOT FOUND")
            elif ch == "5":
                print(" ", greet("Asha"))
                print(" ", greet("Ravi", "Namaste"))
                print(" ", greet(punctuation="?", name="Meera", greeting="Hey"))
                scope_demo()
            elif ch == "6":
                pipeline()
            elif ch == "0":
                print(f"Total operations executed: {operations_count}")
                break
            else:
                print("  Invalid choice.")
        except ValueError:
            print("  Invalid input.")


if __name__ == "__main__":
    main()
