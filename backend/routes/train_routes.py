from flask import Blueprint, jsonify, request

from services.train_service import (
    search_stations,
    search_trains,
    get_all_stations
)


train_bp = Blueprint(
    "train_bp",
    __name__
)


# ============================================================
# STATION SEARCH
# ============================================================

@train_bp.route(
    "/stations",
    methods=["GET"]
)
def stations():

    query = request.args.get(
        "q",
        "",
        type=str
    ).strip()


    results = search_stations(
        query
    )


    formatted = []


    for station in results:

        if not isinstance(
            station,
            dict
        ):

            continue


        formatted.append({

            "id": station.get(
                "id"
            ),

            "code": station.get(
                "code",
                ""
            ),

            "name": station.get(
                "name",
                ""
            ),

            "state": station.get(
                "state",
                ""
            )

        })


    return jsonify({

        "success": True,

        "count": len(formatted),

        "stations": formatted

    })


# ============================================================
# ALL STATIONS
# ============================================================

@train_bp.route(
    "/stations/all",
    methods=["GET"]
)
def all_stations():

    results = get_all_stations()


    return jsonify({

        "success": True,

        "count": len(results),

        "stations": results

    })


# ============================================================
# TRAIN SEARCH
# ============================================================

@train_bp.route(
    "/search",
    methods=["GET"]
)
def search():

    source = request.args.get(
        "from",
        "",
        type=str
    ).strip()


    destination = request.args.get(
        "to",
        "",
        type=str
    ).strip()


    if not source:

        return jsonify({

            "success": False,

            "message":
                "Source station is required.",

            "trains": []

        }), 400


    if not destination:

        return jsonify({

            "success": False,

            "message":
                "Destination station is required.",

            "trains": []

        }), 400


    trains = search_trains(
        source=source,
        destination=destination
    )


    return jsonify({

        "success": True,

        "count": len(trains),

        "trains": trains

    })


# ============================================================
# DEBUG
# ============================================================

@train_bp.route(
    "/debug",
    methods=["GET"]
)
def debug():

    return jsonify({

        "success": True,

        "message":
            "Train API is running."

    })