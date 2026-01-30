import jwt

SECRET = "rbac-secret"

def decode_token(token):
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        return payload["role"]
    except Exception:
        return None
