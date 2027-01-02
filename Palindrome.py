# A palindrome reads the same from both sides, like "madam"

word = input("Enter a wrod") #"madam"
rev = ""

# First, build the reversed version of the word
for ch in word:
    rev = ch + rev

# If both match, it's a palindrome
if word == rev:
    print("Palindrome")
else:
    print("Not a palindrome")
