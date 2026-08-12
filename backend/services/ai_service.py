from services.train_service import search_trains


# ============================================================
# SAFE NUMBER
# ============================================================

def safe_float(
    value,
    default=0
):

    try:

        return float(value)

    except (
        ValueError,
        TypeError
    ):

        return default


def safe_int(
    value,
    default=0
):

    try:

        return int(value)

    except (
        ValueError,
        TypeError
    ):

        return default


# ============================================================
# AI RECOMMENDATION
# ============================================================

def get_recommendation(
    source,
    destination,
    budget=None,
    preference="best"
):

    print("")
    print("=" * 60)
    print("🤖 AI SERVICE")
    print("=" * 60)

    print(
        "SOURCE:",
        source
    )

    print(
        "DESTINATION:",
        destination
    )

    print(
        "BUDGET:",
        budget
    )

    print(
        "PREFERENCE:",
        preference
    )


    # ========================================================
    # FIND TRAINS
    # ========================================================

    trains = search_trains(

        source=source,

        destination=destination

    )


    print(
        "🚆 TRAINS FOUND:",
        len(trains)
    )


    # ========================================================
    # NO TRAIN
    # ========================================================

    if not trains:

        return {

            "success": False,

            "message":
                f"No direct train was found for "
                f"{source.upper()} → "
                f"{destination.upper()}.",

            "recommendations": []

        }


    # ========================================================
    # COPY LIST
    # ========================================================

    trains = list(trains)


    # ========================================================
    # BUDGET FILTER
    # ========================================================

    if budget not in (
        None,
        "",
        0,
        "0"
    ):

        try:

            max_budget = float(
                budget
            )


            filtered = [

                train

                for train in trains

                if safe_float(
                    train.get(
                        "price"
                    ),
                    999999
                ) <= max_budget

            ]


            # Only replace if matching
            # trains actually exist.

            if filtered:

                trains = filtered


            print(
                "💰 BUDGET FILTER:",
                len(trains)
            )


        except (
            ValueError,
            TypeError
        ):

            print(
                "⚠️ Invalid budget:",
                budget
            )


    # ========================================================
    # PREFERENCE
    # ========================================================

    preference = (
        preference
        or "best"
    ).lower().strip()


    # ========================================================
    # CHEAPEST
    # ========================================================

    if preference == "cheapest":

        trains.sort(

            key=lambda train:
                safe_float(
                    train.get(
                        "price"
                    ),
                    999999
                )

        )


    # ========================================================
    # FASTEST
    # ========================================================

    elif preference == "fastest":

        trains.sort(

            key=lambda train:
                safe_int(
                    train.get(
                        "duration_minutes"
                    ),
                    999999
                )

        )


    # ========================================================
    # HIGHEST RATED
    # ========================================================

    elif preference in (
        "rating",
        "highest-rated",
        "highest_rated"
    ):

        trains.sort(

            key=lambda train:
                safe_float(
                    train.get(
                        "rating"
                    ),
                    0
                ),

            reverse=True

        )


    # ========================================================
    # BEST OVERALL
    # ========================================================

    else:

        def score(train):

            price = safe_float(
                train.get(
                    "price"
                ),
                999999
            )


            rating = safe_float(
                train.get(
                    "rating"
                ),
                0
            )


            duration = safe_int(
                train.get(
                    "duration_minutes"
                ),
                999999
            )


            seats = safe_int(
                train.get(
                    "seats_available"
                ),
                0
            )


            # -----------------------------------------------
            # PRICE SCORE
            # -----------------------------------------------

            price_score = max(
                0,
                100 - (
                    price / 30
                )
            )


            # -----------------------------------------------
            # RATING SCORE
            # -----------------------------------------------

            rating_score = (
                rating * 15
            )


            # -----------------------------------------------
            # DURATION SCORE
            # -----------------------------------------------

            duration_score = max(
                0,
                100 - (
                    duration / 30
                )
            )


            # -----------------------------------------------
            # SEAT SCORE
            # -----------------------------------------------

            seat_score = min(
                seats,
                100
            ) / 10


            return (
                price_score
                + rating_score
                + duration_score
                + seat_score
            )


        trains.sort(

            key=score,

            reverse=True

        )


    # ========================================================
    # TOP 5
    # ========================================================

    recommendations = trains[:5]


    # ========================================================
    # ADD AI REASON
    # ========================================================

    for index, train in enumerate(
        recommendations
    ):

        if preference == "cheapest":

            reason = (
                "Best choice because "
                "it has the lowest fare "
                "among the available trains."
            )


        elif preference == "fastest":

            reason = (
                "Best choice because "
                "it has the shortest journey time."
            )


        elif preference in (
            "rating",
            "highest-rated",
            "highest_rated"
        ):

            reason = (
                "Best choice because "
                "it has the highest passenger rating."
            )


        elif index == 0:

            reason = (
                "Best overall choice based on "
                "fare, journey time, rating "
                "and seat availability."
            )


        else:

            reason = (
                "Good alternative with a balance "
                "of price, journey time, rating "
                "and available seats."
            )


        train["ai_reason"] = reason


    # ========================================================
    # RESULT
    # ========================================================

    result = {

        "success": True,

        "message":
            f"Found {len(recommendations)} "
            f"recommended trains.",

        "source":
            source.upper(),

        "destination":
            destination.upper(),

        "preference":
            preference,

        "budget":
            budget,

        "recommendations":
            recommendations

    }


    print(
        "✅ RECOMMENDATIONS:",
        len(recommendations)
    )


    for train in recommendations:

        print(
            "→",
            train.get(
                "train_number"
            ),
            train.get(
                "name"
            )
        )


    print("=" * 60)


    return result