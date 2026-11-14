def rectangle(l, b):
    area = l * b
    perimeter = 2 * (l + b)
    return area, perimeter

length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

a, p = rectangle(length, breadth)

print(f"Area of rectangle = {a}")
print(f"Perimeter of rectangle = {p}")
