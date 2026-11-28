import secrets
import string

def generate_password(length, digits=True, symbols=True):
    if length < 1:
        raise ValueError("Length must be positive")

    chars = string.ascii_letters

    if digits:
        chars += string.digits
    if symbols:
        chars += string.punctuation

    password = ''.join(
        secrets.choice(chars) for _ in range(length)
    )
    return password

print("===== PASSWORD GENERATOR =====")

try:
    length = int(input("Enter password length: "))
    digits = input("Include numbers? (y/n): ").lower() == "y"
    symbols = input("Include symbols? (y/n): ").lower() == "y"

    password = generate_password(length, digits, symbols)
    print("Generated Password:", password)

except ValueError as error:
    print("Error:", error)
