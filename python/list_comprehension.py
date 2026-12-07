# Reverse a list using list comprehension

numbers = [10, 20, 30, 40, 50]

reversed_list = [numbers[i] for i in range(len(numbers) - 1, -1, -1)]

print("Original list:", numbers)
print("Reversed using comprehension:", reversed_list)

# Edge case: empty list
empty_list = []
result = [empty_list[i] for i in range(len(empty_list) - 1, -1, -1)]

print("Empty list:", result)
