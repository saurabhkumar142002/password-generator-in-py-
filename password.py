import random
import string

def generate_password(length, complexity):
    if complexity == 3:
        characters = string.ascii_letters  # only letters
    elif complexity == 4:
        characters = string.ascii_letters + string.digits  # letters + digits
    elif complexity == 6:
        characters = string.ascii_letters + string.digits + string.punctuation  # full set
    else:
        print("Invalid choice! Defaulting to letters + digits + symbols.")
        characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length ))
    return password
print(" Welcome to Password Generator!")

length = int(input("Enter the password desired length: "))

print("\nSelect complexity level:")
print("A. Only Letters")
print("B. Letters + Digits")
print("C. Letters + Digits + Symbols")
complexity = int(input("Enter choice (3/4/6): "))
password = generate_password(length, complexity)

print("\n✅ Your Generated Password is:", password)



