import random
import string

def generate_password(length):
    if length < 4:
        return "Password length must be at least 4 characters!"

    # Character sets
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation

    # Ensure password has at least one of each type
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(special),
    ]

    # Fill the rest with random choices from all character sets
    all_characters = uppercase + lowercase + digits + special
    password += random.choices(all_characters, k=length - 4)

    # Shuffle to avoid predictable order
    random.shuffle(password)

    return "".join(password)


# Ask user input
user_length = int(input("Enter desired password length: "))
print("Generated Password:", generate_password(user_length))
