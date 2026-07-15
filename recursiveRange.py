def recursiveRange(n):
    assert n >= 0, 'Enter a positive integer'
    if n <= 0:
        return 0
    else:
        return n + recursiveRange(n-1)

print(recursiveRange(int(input("enter a number: "))))