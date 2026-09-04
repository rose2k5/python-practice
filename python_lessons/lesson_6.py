# Ask user to enter a password
password = input("Enter Password:")
results = []

# Rule 1: length check
if len(password) >= 8:
    results.append("Length:Passed")
else:
    results.append("Length:Failed")

# Rule 2: number check
found_Digit = False
for character in password:
    if character.isdigit():
        found_Digit = True
if found_Digit:
    results.append("Number:Passed")
else:
    results.append("Number:Failed")

# Rule 3: character check (Uppercase)
found_Uppercase = False
for character in password:
    if character.isupper():
        found_Uppercase = True
if found_Uppercase:
    results.append("Uppercase:Passed")
else:
    results.append("Uppercase:Failed")

# Lowercase character check
found_Lowercase = False
for character in password:
    if character.islower():
        found_Lowercase = True
if found_Lowercase:
    results.append("Lowercase:Passed")
else:
    results.append("Lowercase:Failed")

# Special Characters check
found_SpecialChar = "!@#$%^&*"
found_SpecialChar = False
for character in password:
    if character in "!@#$%^&*":
        found_SpecialChar = True
if found_SpecialChar:
    results.append("Special character passed")
else:
    results.append("Special character failed")
print(results)