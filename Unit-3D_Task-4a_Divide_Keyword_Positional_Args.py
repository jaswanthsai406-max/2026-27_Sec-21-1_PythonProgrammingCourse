def divide(a, b):
    return a / b

result1 = divide(b=10, a=20)
result2 = divide(10, 20)

print(f"Result using keyword arguments = {result1}")
print(f"Result using positional arguments = {result2}")
