# Read the number of test cases
T = int(input())

# Process each test case
for _ in range(T):
    n = int(input())

    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    print(reverse)