
# Day 08 - Python Lists

# 1. Create a List
numbers = [10, 20, 30, 40, 50]
print("Original List:", numbers)

# 2. Access List Elements
print("First Element:", numbers[0])
print("Last Element:", numbers[-1])

# 3. Add Element
numbers.append(60)
print("After Append:", numbers)

# 4. Insert Element
numbers.insert(2, 25)
print("After Insert:", numbers)

# 5. Remove Element
numbers.remove(30)
print("After Remove:", numbers)

# 6. Sort List
numbers.sort()
print("Sorted List:", numbers)

# 7. Reverse List
numbers.reverse()
print("Reversed List:", numbers)

# 8. Find Length
print("List Length:", len(numbers))

# 9. Find Maximum and Minimum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# 10. Traverse List
print("List Elements:")
for item in numbers:
    print(item)
