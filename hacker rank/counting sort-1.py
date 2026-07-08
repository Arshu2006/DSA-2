def countingSort(arr):
    # Create a frequency array of size 100
    count = [0] * 100

    # Count the occurrences of each number
    for num in arr:
        count[num] += 1

    return count


# Driver Code
n = int(input("Enter the number of elements: "))
arr = list(map(int, input("Enter the elements: ").split()))

result = countingSort(arr)

print("\nFrequency Array:")
print(*result)