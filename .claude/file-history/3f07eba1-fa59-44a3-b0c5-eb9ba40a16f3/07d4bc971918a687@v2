# users.py
# Stores demo user credentials with SHA-256 hashed passwords.
# To add a user, generate a hash with:
#   python3 -c "import hashlib; print(hashlib.sha256('yourpassword'.encode()).hexdigest())"
# Then add the username -> hash pair to USERS below.

import hashlib

# Username -> SHA-256 hash of password
USERS = {
    "alice":   hashlib.sha256("password123".encode()).hexdigest(),
    "bob":     hashlib.sha256("securepass".encode()).hexdigest(),
    "demo":    hashlib.sha256("demo1234".encode()).hexdigest(),
}


def verify_password(username: str, password: str) -> bool:
    """Return True if the username exists and the password matches."""
    stored_hash = USERS.get(username.lower().strip())
    if not stored_hash:
        return False
    return hashlib.sha256(password.encode()).hexdigest() == stored_hash
