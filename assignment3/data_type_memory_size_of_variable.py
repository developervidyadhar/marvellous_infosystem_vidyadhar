import sys

Name = "Vidyadhar"
Age = 25
Marks = 99.99

print("Data Type of ", Name, ":", type(Name))
print("Data Type of ", Age, ":", type(Age))
print("Data Type of ", Marks, ":", type(Marks))

print("Memory Address of ", Name, ":", id(Name))
print("Memory Address of ", Age, ":", id(Age))
print("Memory Address of ", Marks, ":", id(Marks))

print("Size of Variable ", Name, ":", sys.getsizeof(Name))
print("Size of Variable ", Age, ":", sys.getsizeof(Age))
print("Size of Variable ", Marks, ":", sys.getsizeof(Marks))

