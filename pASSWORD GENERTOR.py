import secrets
import string
import hashlib

def generate_strong_password(length=16):
    """
    Generates a cryptographically secure, random password.

    The password includes a mix of uppercase letters, lowercase letters,
    digits, and punctuation characters to ensure strength.

    Args:
        length (int): The desired length of the password. Default is 16.

    Returns:
        str: The randomly generated password.
    """
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")

    # Define the character sets for the password
    alphabet = string.ascii_letters + string.digits + string.punctuation

    # Generate a password with a mix of character types
    while True:
        password = ''.join(secrets.choice(alphabet) for _ in range(length))

        # Ensure the password meets complexity requirements
        if (any(c.islower() for c in password) and
            any(c.isupper() for c in password) and
            any(c.isdigit() for c in password) and
            any(c in string.punctuation for c in password)):
            break
    return password

def encrypt_password(password):
    """
    Hashes a password using the SHA-256 algorithm.

    This process is irreversible and is the standard practice for storing
    user passwords securely.

   Args:
       password (str): The plaintext password to hash.

   Returns:
       str: The hexadecimal representation of the hashed password.
   """
   # Encode the password string to bytes before hashing
   password_bytes = password.encode('utf-8')

   # Create a SHA-256 hash object and update it witH the password
   password_hash = hashlib.sha256(password_bytes).hexdigest()

   return password_hash

# Main part of the script
 if __name__ == "__main__":
    try:
        # Step 1: Generate a secure password
        secure_password = generate_strong_password(length=20)
        print(f"Generated Password: {secure_password}")

        # Step 2: Encrypt (hash) the generated password
        encrypted_pass = encrypt_password(secure_password)
        print(f"Encrypted Password (Hash): {encrypted_pass}")

    except ValueError as e:
        print(f"Error: {e}")
