from flask import Flask, jsonify
from flask_cors import CORS

from routes.train_routes import train_bp
from routes.ai_routes import ai_bp
from routes.auth_routes import auth_bp


# ============================================================
# APP
# ============================================================

app = Flask(__name__)


# ============================================================
# SECRET KEY
# ============================================================

# Login session-এর জন্য প্রয়োজন
app.config["SECRET_KEY"] = "railai-development-secret-key"


# ============================================================
# CORS
# ============================================================

CORS(
    app,
    resources={
        r"/api/*": {
            "origins": "*"
        }
    },
    supports_credentials=True
)


# ============================================================
# REGISTER BLUEPRINTS
# ============================================================

# Train API
app.register_blueprint(
    train_bp,
    url_prefix="/api/trains"
)


# AI API
app.register_blueprint(
    ai_bp,
    url_prefix="/api/ai"
)


# Authentication API
app.register_blueprint(
    auth_bp,
    url_prefix="/api/auth"
)


# ============================================================
# HOME
# ============================================================

@app.route("/")
def home():

    return jsonify({

        "success": True,

        "message":
            "AI Train Ticket Advisor API is running",

        "services": {

            "train":
                "/api/trains",

            "ai":
                "/api/ai",

            "auth":
                "/api/auth",

            "health":
                "/api/health"

        }

    })


# ============================================================
# HEALTH
# ============================================================

@app.route("/api/health")
def health():

    return jsonify({

        "success": True,

        "status":
            "healthy",

        "service":
            "AI Train Ticket Advisor"

    })


# ============================================================
# API INFO
# ============================================================

@app.route("/api")
def api_info():

    return jsonify({

        "success": True,

        "message":
            "RailAI API",

        "endpoints": [

            "/api/health",

            "/api/trains/stations",

            "/api/trains/search",

            "/api/trains/health",

            "/api/ai/recommend",

            "/api/auth/register",

            "/api/auth/login",

            "/api/auth/me",

            "/api/auth/logout"

        ]

    })


# ============================================================
# ERROR HANDLER
# ============================================================

@app.errorhandler(404)
def not_found(error):

    return jsonify({

        "success": False,

        "message":
            "API endpoint not found"

    }), 404


# ============================================================
# SERVER
# ============================================================

if __name__ == "__main__":

    print("")

    print("=" * 60)

    print(
        "🚆 AI TRAIN TICKET ADVISOR"
    )

    print("=" * 60)

    print(
        "Backend : http://127.0.0.1:5000"
    )

    print(
        "Health  : http://127.0.0.1:5000/api/health"
    )

    print(
        "Train   : http://127.0.0.1:5000/api/trains"
    )

    print(
        "AI      : http://127.0.0.1:5000/api/ai"
    )

    print(
        "Auth    : http://127.0.0.1:5000/api/auth"
    )

    print("=" * 60)

    print("")

    app.run(

        host="127.0.0.1",

        port=5000,

        debug=True

    )