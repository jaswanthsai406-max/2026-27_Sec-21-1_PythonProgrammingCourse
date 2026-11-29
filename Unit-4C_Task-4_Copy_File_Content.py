source = r"C:\Users\jaswanthsai\Documents\A.J python.py\sample.txt.txt"
destination = r"C:\Users\jaswanthsai\Documents\A.J python.py\copy.txt"

with open(source, "r") as src:
    content = src.read()

with open(destination, "w") as dest:
    dest.write(content)

print("Copied from", source, "to", destination)
