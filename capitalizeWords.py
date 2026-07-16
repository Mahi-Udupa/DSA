def capitalizeWords(str):
    if len(str) == 0:
        return str
    else:
        return str[0].upper() + capitalizeWords(str[1:])


print(capitalizeWords(input("Enter a string: ")))