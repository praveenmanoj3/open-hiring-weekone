n = int(input("Enter a number: "))
print("Even" if n % 2 == 0 else "Odd")
total = 0
for i in range(1, n + 1):
    total += i
print("Sum from 1 to", n, "=", total)
