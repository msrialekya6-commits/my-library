numbers = [10, 5, 8, 3, 8, 10, 1]

print("Original:", numbers)
print("Sorted:", sorted(numbers))
print("Unique:", list(dict.fromkeys(numbers)))
print("Max:", max(numbers))
print("Min:", min(numbers))
print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))