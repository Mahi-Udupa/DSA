def power(n,m):
    assert n >0 and m >= 0 and int(n) == n and int(m) == m, "Number Should be a positive interger"
    if m == 0:
        return 1
    else:
        return n * power(n, m-1)

print(power(int(input("Enter a number: ")), int(input("Enter the power: "))))