# 5. Character type
character = input("Character: ")

if character.isupper():
    print("Uppercase")
elif character.islower():
    print("Lowercase")
elif character.isdigit():
    print("Digit")
else:
    print("Special symbol")