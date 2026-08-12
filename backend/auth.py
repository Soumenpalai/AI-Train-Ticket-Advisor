from flask import Blueprint, request, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash

from database import get_db


auth_bp = Blueprint(
    "auth_bp",
    __name__,
    url_prefix="/api/auth"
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


    connection = get_db()

    cursor = connection.cursor()


    try:

        cursor.execute(
            """
            SELECT id
            FROM users
            WHERE email = ?
            """,
            (email,)
        )

        existing_user = cursor.fetchone()


        if existing_user:

            connection.close()

            return jsonify({

                "success": False,

                "message":
                    "Email already registered."

            }), 409


        password_hash = generate_password_hash(
            password
        )


        cursor.execute(
            """
            INSERT INTO users
            (name, email, password)
            VALUES (?, ?, ?)
            """,
            (
                name,
                email,
                password_hash
            )
        )


        user_id = cursor.lastrowid

        connection.commit()

        connection.close()


        session["user_id"] = user_id

        session["user_name"] = name

        session["user_email"] = email


        return jsonify({

            "success": True,

            "message":
                "Registration successful.",

            "user": {

                "id": user_id,

                "name": name,

                "email": email

            }

        })


    except Exception as error:

        connection.close()

        print(
            "❌ REGISTER ERROR:",
            repr(error)
        )


        return jsonify({

            "success": False,

            "message":
                "Registration failed."

        }), 500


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


    connection = get_db()

    cursor = connection.cursor()


    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE email = ?
        """,
        (email,)
    )


    user = cursor.fetchone()

    connection.close()


    if not user:

        return jsonify({

            "success": False,

            "message":
                "Invalid email or password."

        }), 401


    password_valid = check_password_hash(
        user["password"],
        password
    )


    if not password_valid:

        return jsonify({

            "success": False,

            "message":
                "Invalid email or password."

        }), 401


    session["user_id"] = user["id"]

    session["user_name"] = user["name"]

    session["user_email"] = user["email"]


    return jsonify({

        "success": True,

        "message":
            "Login successful.",

        "user": {

            "id":
                user["id"],

            "name":
                user["name"],

            "email":
                user["email"]

        }

    })


# ============================================================
# CURRENT USER
# ============================================================

@auth_bp.route(
    "/me",
    methods=["GET"]
)
def current_user():

    user_id = session.get(
        "user_id"
    )


    if not user_id:

        return jsonify({

            "success": False,

            "logged_in": False

        })


    return jsonify({

        "success": True,

        "logged_in": True,

        "user": {

            "id":
                user_id,

            "name":
                session.get(
                    "user_name"
                ),

            "email":
                session.get(
                    "user_email"
                )

        }

    })


# ============================================================
# LOGOUT
# ============================================================

@auth_bp.route(
    "/logout",
    methods=["POST"]
)
def logout():

    session.clear()


    return jsonify({

        "success": True,

        "message":
            "Logged out successfully."

    })