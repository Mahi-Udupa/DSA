def isPalindrome(str):
    if len(str) <= 1:
        return str
    else:
        return isPalindrome(str[1:]) + str[0]


string = input("Enter a string: ")
if string == isPalindrome(string):
    print("It is a palindrome")
else:
    print("Not a palindrome")
