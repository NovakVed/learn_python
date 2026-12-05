a = "Hello, World!"
print(a.upper())  # hello, world!
print(a.lower())  # hello, world!

b = " Hello, World! "
print(b.strip())  # Hello, World!
print(b.replace("H", "J"))

print(b.strip().lower().split(", "))  # ["hello", "world!"]
