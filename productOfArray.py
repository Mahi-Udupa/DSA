def productOfArray(arr):
    if len(arr) == 0:
        return 1
    else:
        return arr[0] * productOfArray(arr[1:])
    

print(productOfArray(list(map(int, input("Enter a list of number: ").split(" ")))))