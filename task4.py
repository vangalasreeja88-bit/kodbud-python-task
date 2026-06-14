import re

print("=" * 55)
print("         🔐 PASSWORD STRENGTH CHECKER")
print("=" * 55)

password = input("\nEnter your password: ")

score = 0

# Check Length
if len(password) >= 8:
    score += 1

# Check Uppercase Letter
if re.search(r"[A-Z]", password):
    score += 1

# Check Number
if re.search(r"\d", password):
    score += 1

# Check Special Character
if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1

print("\nPassword Analysis")
print("-" * 30)

if score == 4:
    print("✅ Strong Password")
elif score == 3:
    print("⚠️ Moderate Password")
else:
    print("❌ Weak Password")

print("\nRequirements Check:")

print("✔ Minimum 8 Characters" if len(password) >= 8 else "✘ Minimum 8 Characters")
print("✔ Contains Uppercase Letter" if re.search(r"[A-Z]", password) else "✘ Contains Uppercase Letter")
print("✔ Contains Number" if re.search(r"\d", password) else "✘ Contains Number")
print("✔ Contains Special Character" if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) else "✘ Contains Special Character")

print(f"\nPassword Score: {score}/4")
