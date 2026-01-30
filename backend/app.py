from flask import Flask, request, jsonify
from functools import wraps

app = Flask(__name__)

# -----------------------------
# Mock user database
# -----------------------------
USERS = {
    "admin": {"password": "admin123", "role": "admin"},
    "rm": {"password": "rm123", "role": "rm"},
    "ops": {"password": "ops123", "role": "ops"},
    "customer": {"password": "cust123", "role": "customer"},
}

# -----------------------------
# Fake JWT generator (mock)
# -----------------------------
def generate_token(username, role):
    # Example: fake-jwt-token-admin
    return f"fake-jwt-token-{role}"

# -----------------------------
# Role-based auth decorator
# -----------------------------
def require_role(allowed_roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization")

            if not auth_header or not auth_header.startswith("Bearer "):
                return jsonify({"error": "Unauthorized"}), 401

            token = auth_header.split(" ")[1]

            # Extract role from fake token
            if not token.startswith("fake-jwt-token-"):
                return jsonify({"error": "Invalid token"}), 401

            role = token.replace("fake-jwt-token-", "")

            if role not in allowed_roles:
                return jsonify({"error": "Forbidden"}), 403

            return func(*args, **kwargs)
        return wrapper
    return decorator

# -----------------------------
# Health check
# -----------------------------
@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "RBAC API running"}), 200

# -----------------------------
# Login endpoint
# -----------------------------
@app.route("/auth/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Missing request body"}), 400

    username = data.get("username")
    password = data.get("password")

    user = USERS.get(username)

    if not user or user["password"] != password:
        return jsonify({"error": "Invalid credentials"}), 401

    token = generate_token(username, user["role"])

    return jsonify({
        "access_token": token,
        "role": user["role"]
    }), 200

# -----------------------------
# Protected RBAC routes
# -----------------------------

# Admin-only
@app.route("/admin/dashboard", methods=["GET"])
@require_role(["admin"])
def admin_dashboard():
    return jsonify({"message": "Admin dashboard access granted"}), 200


# Customer-only
@app.route("/account/view", methods=["GET"])
@require_role(["customer"])
def customer_account():
    return jsonify({"message": "Customer account details"}), 200


# Admin-only (Ops should be forbidden)
@app.route("/loan/approve", methods=["POST"])
@require_role(["admin"])
def approve_loan():
    return jsonify({"message": "Loan approved"}), 200


# -----------------------------
# App runner
# -----------------------------
if __name__ == "__main__":
    app.run(port=5000, debug=True)
