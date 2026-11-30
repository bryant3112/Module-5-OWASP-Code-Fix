import secrets
import time
from werkzeug.security import generate_password_hash

reset_tokens = {}

def create_reset_token(email):
    token = secrets.token_urlsafe(32)

    reset_tokens[token] = {
        "email": email,
        "expires": time.time() + 900
    }

    return token

def reset_password(token, new_password, users):
    data = reset_tokens.get(token)

    if data is None or time.time() >= data["expires"]:
        return "Invalid or expired token"

    if len(new_password) < 15:
        return "Password is too short"

    email = data["email"]

    if email not in users:
        return "Invalid account"

    users[email] = generate_password_hash(new_password)

    del reset_tokens[token]

    return "Password reset succesful"