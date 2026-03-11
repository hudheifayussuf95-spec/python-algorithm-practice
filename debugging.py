# Example 1: Missing colon
# Wrong
# for i in range(5)
#     print(i)

# Correct
for i in range(5):
    print(i)


# Example 2: Index error
numbers = [1, 2, 3]

# Wrong
# print(numbers[3])

# Correct
print(numbers[2])