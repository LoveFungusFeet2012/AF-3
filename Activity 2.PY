import random
chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

# Length of the code
Length = 12


# Generating random password
password = ""
for i in range(8):
    password += random.choice(chars)

password = list(password)
random.shuffle(password)

print("".join(password))