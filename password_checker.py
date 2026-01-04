import string

password = input("Enter password: ")

# Character checks
has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_special = any(c in string.punctuation for c in password)

char_types = [has_upper, has_lower, has_digit, has_special]
length = len(password)
score = 0

# Check common passwords
with open("10k-most-common(1).txt", "r") as f:
    common_passwords = set(f.read().splitlines())

if password in common_passwords:
    print("❌ Password found in common password list")
    exit()

# Length scoring
if length > 8:
    score += 1
if length > 12:
    score += 1
if length > 17:
    score += 1
if length > 20:
    score += 1

# Character variety scoring
types_used = sum(char_types)

if types_used >= 2:
    score += 1
if types_used >= 3:
    score += 1
if types_used == 4:
    score += 1

print(f"✔ Character types used: {types_used}/4")

# Final strength evaluation
if score < 4:
    print("🔴 Password strength: WEAK")
elif score <= 6:
    print("🟠 Password strength: MEDIUM")
else:
    print("🟢 Password strength: STRONG")
