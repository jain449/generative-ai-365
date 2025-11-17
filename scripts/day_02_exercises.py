# Day 02 Python Refresher Exercises

# 1. Basic Types
a = 10
b = 3.14
c = "Generative AI"
d = True

print(type(a), type(b), type(c), type(d))

# 2. Lists & operations
numbers = [1, 2, 3, 4, 5]
squared = [x**2 for x in numbers]
print("Squared:", squared)

# 3. Dictionary usage
student = {
    "name": "Gaurav",
    "course": "Gen AI",
    "day": 2
}
print(student["name"], student.get("course"), student.get("name"))

# 4. Loops & conditions
for i in range(0, 6):
    if i % 2 == 0:
        print(i, "is even")
    else:
        print(i, "is odd")

# 5. Functions
def add(a, b):
    return a + b

print("Add:", add(5, 7))

# 6. Lambda
multiply = lambda x, y: x * y
print("Multiply:", multiply(3, 4))

# 7. Classes
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}!"

p = Person("Gaurav")
print(p.greet())

# 8. File handling
with open("sample.txt", "w") as f:
    f.write("This is a sample file from Day 2.\n")

print("File written successfully.")