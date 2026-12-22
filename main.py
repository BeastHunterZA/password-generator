import secrets
import string

groups = [
    string.ascii_lowercase,
    string.ascii_uppercase,
    string.digits,
    string.punctuation,
]
all_characters = "".join(groups)

while True:
    try:
        length = int(input("Enter the length of the password: "))
        if length >= 8:
            break
        print("Use at least 8 characters.")
    except ValueError:
        print("Please enter a whole number.")

# one character from each group
password = [secrets.choice(group) for group in groups]

# fill the rest from all characters
for _ in range(length - len(groups)):
    password.append(secrets.choice(all_characters))

# mix them so the first four aren't predictable
secrets.SystemRandom().shuffle(password)

print("".join(password))
