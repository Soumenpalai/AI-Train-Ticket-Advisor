from flask import Blueprint, jsonify, request

from services.ai_service import get_recommendation


ai_bp = Blueprint(
    "ai_routes",
    __name__
)


@ai_bp.route(
    "/recommend",
    methods=["POST"]
)
def recommend():

    try:

        data = request.get_json(
            silent=True
        ) or {}

        print("")
        print("=" * 60)
        print("🤖 AI RECOMMENDATION REQUEST")
        print("=" * 60)
        print("DATA:", data)

        source = str(
            data.get("source", "")
        ).strip()

        destination = str(
            data.get("destination", "")
        ).strip()

        budget = data.get(
            "budget"
        )

        preference = str(
            data.get(
                "preference",
                "best"
            )
        ).strip().lower()


        print("SOURCE:", source)
        print("DESTINATION:", destination)
        print("BUDGET:", budget)
        print("PREFERENCE:", preference)


        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if not source:

            return jsonify({

                "success": False,

                "message":
                    "Source station is required.",

                "recommendations": []

            }), 400


        if not destination:

            return jsonify({

                "success": False,

                "message":
                    "Destination station is required.",

                "recommendations": []

            }), 400


        # ----------------------------------------------------
        # AI SERVICE
        # ----------------------------------------------------

        result = get_recommendation(

            source=source,

            destination=destination,

            budget=budget,

            preference=preference

        )


        print("🤖 AI RESULT:", result)

        print("=" * 60)


        return jsonify(
            result
        )


    except Exception as error:

        print("")
        print("❌ AI ROUTE ERROR")
        print(repr(error))
        print("")


        return jsonify({

            "success": False,

            "message":
                "AI recommendation failed.",

            "error":
                str(error),

            "recommendations": []

        }), 500