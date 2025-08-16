import random
import string

def generate_password(length=12):
    print("🔐 Generating a secure password...")

    if length < 4:
        return "⚠️ Password length should be at least 4 characters."

    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    # Make sure password has at least one character from each set
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest with random choices from all sets combined
    all_characters = lowercase + uppercase + digits + symbols
    password += random.choices(all_characters, k=length - 4)

    # Shuffle to make it unpredictable
    random.shuffle(password)

    # Join the list into a string
    return ''.join(password)

# Ask user for desired length
try:
    user_length = int(input("Enter desired password length (minimum 4): "))
    password = generate_password(user_length)
    print(f"🔑 Your generated password: {password}")
except ValueError:
    print("⚠️ Please enter a valid number.")
