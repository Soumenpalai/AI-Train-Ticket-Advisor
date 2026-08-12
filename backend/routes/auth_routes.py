from flask import Blueprint, request, jsonify
from pathlib import Path
import json
import hashlib
import secrets


auth_bp = Blueprint("auth_bp", __name__)


# ============================================================
# PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

USERS_FILE = DATA_DIR / "users.json"


DATA_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# PASSWORD HASH
# ============================================================

def hash_password(password):

    return hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()


# ============================================================
# LOAD USERS
# ============================================================

def load_users():

    if not USERS_FILE.exists():

        USERS_FILE.write_text(
            "[]",
            encoding="utf-8"
        )

        return []


    try:

        return json.loads(
            USERS_FILE.read_text(
                encoding="utf-8"
            )
        )

    except Exception:

        return []


# ============================================================
# SAVE USERS
# ============================================================

def save_users(users):

    USERS_FILE.write_text(

        json.dumps(
            users,
            indent=4,
            ensure_ascii=False
        ),

        encoding="utf-8"
    )


# ============================================================
# REGISTER
# ============================================================

@auth_bp.route(
    "/register",
    methods=["POST"]
)
def register():

    data = request.get_json(
        silent=True
    ) or {}


    name = str(
        data.get("name", "")
    ).strip()


    email = str(
        data.get("email", "")
    ).strip().lower()


    password = str(
        data.get("password", "")
    )


    # --------------------------------------------------------
    # Validation
    # --------------------------------------------------------

    if not name:

        return jsonify({

            "success": False,

            "message":
                "Name is required."

        }), 400


    if not email:

        return jsonify({

            "success": False,

            "message":
                "Email is required."

        }), 400


    if len(password) < 6:

        return jsonify({

            "success": False,

            "message":
                "Password must be at least 6 characters."

        }), 400


    users = load_users()


    # --------------------------------------------------------
    # Duplicate email
    # --------------------------------------------------------

    for user in users:

        if user.get("email") == email:

            return jsonify({

                "success": False,

                "message":
                    "Email already registered."

            }), 409


    # --------------------------------------------------------
    # Create user
    # --------------------------------------------------------

    user = {

        "id":
            secrets.token_hex(8),

        "name":
            name,

        "email":
            email,

        "password":
            hash_password(password)

    }


    users.append(user)

    save_users(users)


    return jsonify({

        "success": True,

        "message":
            "Registration successful.",

        "user": {

            "id":
                user["id"],

            "name":
                user["name"],

            "email":
                user["email"]

        }

    }), 201


# ============================================================
# LOGIN
# ============================================================

@auth_bp.route(
    "/login",
    methods=["POST"]
)
def login():

    data = request.get_json(
        silent=True
    ) or {}


    email = str(
        data.get("email", "")
    ).strip().lower()


    password = str(
        data.get("password", "")
    )


    if not email or not password:

        return jsonify({

            "success": False,

            "message":
                "Email and password are required."

        }), 400


    users = load_users()


    password_hash = hash_password(
        password
    )


    for user in users:

        if (
            user.get("email") == email
            and
            user.get("password") == password_hash
        ):

            token = secrets.token_hex(32)


            return jsonify({

                "success": True,

                "message":
                    "Login successful.",

                "token":
                    token,

                "user": {

                    "id":
                        user["id"],

                    "name":
                        user["name"],

                    "email":
                        user["email"]

                }

            })


    return jsonify({

        "success": False,

        "message":
            "Invalid email or password."

    }), 401


# ============================================================
# HEALTH
# ============================================================

@auth_bp.route(
    "/health",
    methods=["GET"]
)
def auth_health():

    return jsonify({

        "success": True,

        "service":
            "authentication"

    })