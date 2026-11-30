import hashlib
import os

def hash_password(password):
    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        600000
    )

    return salt.hex() + ":" + password_hash.hex()
 
print(hash_password("TestPassword123"))