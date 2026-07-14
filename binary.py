def decimalToBinary(m):
    assert m >= 0, 'Enter a positive decimal number'
    if m == 0:
        return 0
    else:
        return (m % 2) + 10 * decimalToBinary(int(m/2))

print(decimalToBinary(int(input("Enter a decimal Number: "))))