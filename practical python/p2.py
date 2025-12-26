import re

def check_password_strength(password):
    missing = []

    if len(password) < 8:
        missing.append("minimum 8 characters")

    if not re.search(r"[A-Z]", password):
        missing.append("an uppercase letter")

    if not re.search(r"[a-z]", password):
        missing.append("a lowercase letter")

    if not re.search(r"[0-9]", password):
        missing.append("a number")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        missing.append("a special symbol")

    if not missing:
        strength = "Strong"
    elif len(missing) <= 2:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, missing


# ----------- Main Program -----------
print("Password checker")
print("----------------")
password = input("Enter your password: ")

strength, missing_conditions = check_password_strength(password)

print("\n🔐 Password Strength:", strength)

if missing_conditions:
    print("❌ Missing conditions:")
    for condition in missing_conditions:
        print("-", condition)
else:
    print("✅ Password meets all security requirements!")
