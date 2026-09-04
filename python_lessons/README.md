# Password Strength Checker

A simple Python program that checks the strength of a password entered by the user, based on 5 common security rules.

## How to Run

python3 lesson_6.py

## Rules Checked

The password is checked against the following rules:
- At least 8 characters long
- Contains at least one number (0-9)
- Contains at least one uppercase letter (A-Z)
- Contains at least one lowercase letter (a-z)
- Contains at least one special character (!@#$%^&*)

## Output

After entering a password, the program checks it against each rule individually and gives feedback on whether each specific rule passed or failed — not just one overall result.

## Pseudocode

```
ask user for password
create an empty results list

# Rule 1: length
if length of password >= 8:
    add "Length: passed" to results
else:
    add "Length: failed" to results

# Rules 2-4: number, uppercase, lowercase (same pattern each time)
set a tracker to False (e.g. found_digit = False)
for each character in password:
    if character meets the rule (e.g. is a digit):
        set tracker to True
if tracker is True:
    add "<Rule>: passed" to results
else:
    add "<Rule>: failed" to results

# Rule 5: special character
set found_special_char to False
for each character in password:
    if character is in the special character set "!@#$%^&*":
        set found_special_char to True
if found_special_char is True:
    add "Special character: passed" to results
else:
    add "Special character: failed" to results

print results
```
