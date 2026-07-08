def matchingStrings(stringList, queries):
    result = []

    for query in queries:
        count = 0
        for string in stringList:
            if string == query:
                count += 1
        result.append(count)

    return result


# Number of strings
stringList_count = int(input("Enter number of strings: "))

stringList = []

print("Enter the strings:")
for _ in range(stringList_count):
    stringList.append(input())

# Number of queries
queries_count = int(input("Enter number of queries: "))

queries = []

print("Enter the queries:")
for _ in range(queries_count):
    queries.append(input())

# Get the result
result = matchingStrings(stringList, queries)

print("\nOutput:")
for i in result:
    print(i)