import secrets
import string

# Secure password generator function
def passgen(length=8, mode='all', count=1):
    # Defining character sets for different security needs
    source = {
        'all': string.ascii_letters + string.digits + string.punctuation,
        'l': string.ascii_letters, # Letters only
        'd': string.digits,        # Digits only
        's': string.punctuation    # Special characters only
}.get(mode, string.ascii_letters + string.digits + string.punctuation)

    for _ in range(count):
        # secrets.choice is used for cryptographically secure randomness
        password = ''.join(secrets.choice(source) for _ in range(length))
        yield password # This makes the function a generator

# Example: Generating and printing 10 secure passwords
for i in passgen(count=10):
    print(i)
