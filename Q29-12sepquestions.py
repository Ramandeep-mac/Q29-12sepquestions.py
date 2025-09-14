Python 3.13.7 (v3.13.7:bcee1c32211, Aug 14 2025, 19:10:51) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> # Write a python prograzm to check if a string is a palindrome.
... s = str(input("Enter a string: "))
... 
... if s == s[::-1]:
...     print("Yes")
... else:
...     print("No")
