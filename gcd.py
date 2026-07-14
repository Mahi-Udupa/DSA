def gcd(m, n):
    assert m > 0 and n > 0, 'Enter positive intergers'
    if m%n == 0:
        return n
    else:
        return gcd(m = n, n = m%n)

print(gcd(m = int(input("Enter first number: ")), n = int(input("Enter second number: "))))