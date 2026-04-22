# Ruzzel Nueva
# TUPLE ACTIVITIES (Ordered, immutable, indexed)

# Activity 1: Access Elements
# Task: Print the first and last item
print("\nActivity 1: Access Elements")
colors = ("red", "green", "blue")
print(f"First item: {colors[0]}")
print(f"Last item: {colors[-1]}")

# Activity 2: Slicing
# Task: Print (20, 30, 40)
print("\nActivity 2: Slicing")
numbers = (10, 20, 30, 40, 50)
# Slice starts at index 1 and ends before index 4
print(numbers[1:4])

# Activity 3: Tuple Methods
# Task: Count how many times 2 appears and find index of 3
print("\nActivity 3: Tuple Methods")
nums = (1, 2, 2, 3, 2)
print(f"Count of 2: {nums.count(2)}")
print(f"Index of 3: {nums.index(3)}")

# Activity 4: Tuple Packing & Unpacking
# Task: Assign values to x and y
print("\nActivity 4: Tuple Packing & Unpacking")
point = (5, 10)
x, y = point  # Unpacking
print(f"x = {x}, y = {y}")

# Activity 5 (Challenge): Combine Tuples

# Task: Combine and repeat twice
print("\nActivity 5: Combine Tuples")
t1 = (1, 2)
t2 = (3, 4)

# Combine using + and repeat using *
combined = (t1 + t2) * 2
print(combined)
