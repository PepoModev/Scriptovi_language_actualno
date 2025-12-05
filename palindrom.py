def is_palindrome(s):
    return s == s[::-1]

text = input("Enter:")

if is_palindrome(text):
    print("Yes")
else:
    print("No")