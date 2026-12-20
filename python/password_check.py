password = input("Password: ")

has_number = False
has_capital = False

if len(password) < 12:
    print("Too short (need at least 12 characters)")

for ch in password:
    if ch.isdigit():
        has_number = True
    if ch.isupper():
        has_capital = True

if not has_number:
    print("No number")

if not has_capital:
    print("No capital letter")

if len(password) >= 12 and has_number and has_capital:
    print("Result: STRONG")
else:
    print("Result: WEAK")
