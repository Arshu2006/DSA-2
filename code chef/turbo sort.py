# Read the number of elements
n = int(input())

arr = []

# Read the elements
for _ in range(n):
    arr.append(int(input()))

# Sort the list
arr.sort()

# Print the sorted list
for num in arr:
    print(num)