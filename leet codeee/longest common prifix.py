def longestCommonPrefix(strs):
    prefix = strs[0]

    for word in strs[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

            if prefix == "":
                return ""

    return prefix


strs = input("Enter the strings separated by spaces: ").split()

print("Longest Common Prefix:", longestCommonPrefix(strs))