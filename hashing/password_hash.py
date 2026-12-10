import bcrypt



def passwords_hasher(password):
    """
    This function accepts a passwords string,
    encodes it into bytes,
    generates a random salt,
    and returns the bcrypt hash.
    """

    encoded_passwords = passwords.encode("utf-8")

    salt = bcrypt.gensalt()

    hashed_passwords = bcrypt.hashpw(
        encoded_passwords,
        salt
    )

    return hashed_passwords


user_passwords = input("Enter a password: ")

hashed_passwords = password_hasher(user_passwords)

print(f"Original Passwords: {user_passwords}")
print(f"Hashed Passwords: {hashed_passwords.decode()}")
