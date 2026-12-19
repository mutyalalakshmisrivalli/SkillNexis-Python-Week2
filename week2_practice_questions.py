# Week 2 Practice Questions

# 1. Create a list and perform CRUD operations.
items = ["pen", "book", "pencil"]
print("Original list:", items)
items.append("eraser")                 # Create
print("After adding:", items)
items[0] = "blue pen"                 # Update
print("After updating:", items)
items.remove("book")                  # Delete
print("After deleting:", items)
print("Read list:", items)             # Read

# 2. Count word frequency using a dictionary.
sentence = "python is easy and python is useful"
frequency = {}
for word in sentence.split():
    frequency[word] = frequency.get(word, 0) + 1
print("\nWord frequency:", frequency)

# 3. Use nested loops to print a pattern.
print("\nPattern:")
for row in range(1, 5):
    for column in range(row):
        print("*", end=" ")
    print()

# 4. Find the largest and smallest number in a list.
numbers = [14, 3, 27, 8, 19]
print("\nNumbers:", numbers)
print("Largest:", max(numbers))
print("Smallest:", min(numbers))

# 5. Sort a list using sort() and a lambda key.
words = ["banana", "fig", "apple", "kiwi"]
words.sort(key=lambda word: len(word))
print("\nWords sorted by length:", words)
