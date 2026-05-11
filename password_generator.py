import random
import string

def generate_password(length):
    # All characters included by default
    characters = string.ascii_letters + string.digits + string.punctuation
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def check_strength(length):
    if length >= 12:
        return "Strong "
    elif length >= 8:
        return "Medium "
    else:
        return "Weak "

# -------- Main Program --------
print("🔐 PASSWORD GENERATOR")

try:
    length = int(input("Enter password length: "))
except:
    print("❌ Invalid input! Enter a number.")
    exit()

password = generate_password(length)
strength = check_strength(length)

print("\nGenerated Password:", password)
print("Password Strength:", strength)