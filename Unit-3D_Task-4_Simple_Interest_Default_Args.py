def simple_interest(principal, time, rate=5):
    si = (principal * time * rate) / 100
    return si

p = float(input("Enter principal: "))
t = float(input("Enter time: "))

si1 = simple_interest(p, t)
print(f"Simple Interest with default rate = {si1}")

r = float(input("Enter rate: "))

si2 = simple_interest(p, t, r)
print(f"Simple Interest with explicit rate = {si2}")
