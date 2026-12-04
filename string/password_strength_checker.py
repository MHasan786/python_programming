print("===== PASSWORD STRENGTH CHECKER =====")

password = input("Enter your password: ")

length_ok = len(password) >= 8

is_upper = any(char.isupper() for char in password)
is_lower = any(char.islower() for char in password)
is_digit = any(char.isdigit() for char in password)
is_specil = any(not char.isalnum() and not char.isdigit() for char in password)

score = sum([
    length_ok,
    is_upper,
    is_lower,
    is_digit,
    is_specil
])

print("\n===== PASSWORD REPORT =====")

print("Length at least 8: ",length_ok)
print("Containe uppercase: ",is_upper)
print("Containe lowercase: ",is_lower)
print("Containe digit: ",is_digit)
print("Containe specil characther: ",is_specil)

if score >= 8:
    print("\nPassword Strength: Strong")
elif score >= 5 and score < 8:
    print("\nPassword Strength: Medium")
else:
    print("\nPassword Strength: Weak")
