def sumOfDigits(n):
    assert n >= 0 and int(n) == n, "Number Should be a positive interger"
    if n == 0:
        return 0
    else:
        return n % 10 + sumOfDigits(n // 10)

print(sumOfDigits(int(input("Enter a number: "))))