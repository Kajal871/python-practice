# Reverse a string without using the [::-1] shortcut

s = input("Enter string here")
rev = ""

for ch in s:
    # Put each new letter in front, so the last letter ends up first
    rev = ch + rev

print(rev)  # olleh
