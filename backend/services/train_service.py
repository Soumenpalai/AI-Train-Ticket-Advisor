import json
from pathlib import Path


# ============================================================
# PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"

STATIONS_FILE = DATA_DIR / "stations_full.json"

TRAINS_FILE = DATA_DIR / "trains.json"


print("")
print("=" * 60)
print("🚆 TRAIN SERVICE")
print("=" * 60)
print("STATIONS FILE:", STATIONS_FILE)
print("STATIONS EXISTS:", STATIONS_FILE.exists())
print("TRAINS FILE:", TRAINS_FILE)
print("TRAINS EXISTS:", TRAINS_FILE.exists())
print("=" * 60)
print("")


# ============================================================
# JSON LOADER
# ============================================================

def load_json(file_path, default=None):

    if default is None:
        default = []


    if not file_path.exists():

        print(
            "❌ FILE NOT FOUND:",
            file_path
        )

        return default


    try:

        with open(
            file_path,
            "r",
            encoding="utf-8-sig"
        ) as file:

            return json.load(file)


    except json.JSONDecodeError as error:

        print(
            "❌ JSON ERROR:",
            file_path
        )

        print(error)

        return default


    except Exception as error:

        print(
            "❌ ERROR LOADING:",
            file_path
        )

        print(error)

        return default


# ============================================================
# NORMALIZE
# ============================================================

def normalize(value):

    return str(
        value or ""
    ).strip().casefold()


# ============================================================
# STATIONS
# ============================================================

def load_stations():

    data = load_json(
        STATIONS_FILE,
        []
    )


    if isinstance(data, list):

        return data


    if isinstance(data, dict):

        stations = data.get(
            "stations",
            []
        )

        if isinstance(
            stations,
            list
        ):

            return stations


    return []


# ============================================================
# TRAINS
# ============================================================

def load_trains():

    data = load_json(
        TRAINS_FILE,
        []
    )


    if isinstance(data, list):

        return data


    if isinstance(data, dict):

        trains = data.get(
            "trains",
            []
        )

        if isinstance(
            trains,
            list
        ):

            return trains


    return []


# ============================================================
# GET ALL STATIONS
# ============================================================

def get_all_stations():

    stations = load_stations()

    result = []


    for index, station in enumerate(
        stations,
        start=1
    ):

        if not isinstance(
            station,
            dict
        ):

            continue


        result.append({

            "id": station.get(
                "id",
                index
            ),

            "code": str(
                station.get(
                    "code",
                    ""
                )
            ).strip(),

            "name": str(
                station.get(
                    "name",
                    ""
                )
            ).strip(),

            "state": str(
                station.get(
                    "state",
                    ""
                )
            ).strip()

        })


    return result


# ============================================================
# STATION SEARCH
# ============================================================

def search_stations(query=""):

    stations = get_all_stations()

    query = normalize(query)


    if not query:

        return stations


    results = []


    for station in stations:

        code = normalize(
            station.get("code")
        )

        name = normalize(
            station.get("name")
        )

        state = normalize(
            station.get("state")
        )


        if (
            query in code
            or query in name
            or query in state
        ):

            results.append(
                station
            )


        if len(results) >= 50:

            break


    return results


# ============================================================
# STATION MAPS
# ============================================================

def build_station_maps():

    stations = load_stations()


    by_code = {}

    by_name = {}


    for station in stations:

        if not isinstance(
            station,
            dict
        ):

            continue


        code = normalize(
            station.get("code")
        )

        name = normalize(
            station.get("name")
        )


        if code:

            by_code[code] = station


        if name:

            by_name[name] = station


    return (
        by_code,
        by_name
    )


# ============================================================
# FIND STATION
# ============================================================

def find_station(query):

    query = normalize(query)


    if not query:

        return None


    by_code, by_name = (
        build_station_maps()
    )


    # Exact code

    if query in by_code:

        return by_code[query]


    # Exact name

    if query in by_name:

        return by_name[query]


    # Partial code

    for code, station in by_code.items():

        if query in code:

            return station


    # Partial name

    for name, station in by_name.items():

        if query in name:

            return station


    return None


# ============================================================
# STATION MATCH
# ============================================================

def station_matches(
    train_value,
    search_value
):

    train_value = normalize(
        train_value
    )

    search_value = normalize(
        search_value
    )


    if not search_value:

        return True


    if not train_value:

        return False


    # Direct match

    if train_value == search_value:

        return True


    # Partial match

    if (
        search_value in train_value
        or train_value in search_value
    ):

        return True


    # Resolve station code/name

    station = find_station(
        search_value
    )


    if station:

        station_code = normalize(
            station.get("code")
        )

        station_name = normalize(
            station.get("name")
        )


        if train_value in (
            station_code,
            station_name
        ):

            return True


        if (
            station_name in train_value
            or train_value in station_name
        ):

            return True


        if (
            station_code in train_value
            or train_value in station_code
        ):

            return True


    return False


# ============================================================
# SEARCH TRAINS
# ============================================================

def search_trains(
    source=None,
    destination=None
):

    trains = load_trains()


    source = normalize(
        source
    )

    destination = normalize(
        destination
    )


    print("")
    print("-" * 60)
    print("🚆 TRAIN SEARCH")
    print("FROM:", source)
    print("TO:", destination)
    print("TOTAL TRAINS:", len(trains))
    print("-" * 60)


    results = []


    for train in trains:

        if not isinstance(
            train,
            dict
        ):

            continue


        train_source = normalize(
            train.get("source")
        )

        train_destination = normalize(
            train.get("destination")
        )


        source_ok = station_matches(
            train_source,
            source
        )

        destination_ok = station_matches(
            train_destination,
            destination
        )


        if (
            source_ok
            and destination_ok
        ):

            results.append(
                dict(train)
            )


    print(
        "✅ MATCHED TRAINS:",
        len(results)
    )

    print("-" * 60)


    return results


# ============================================================
# EXPORT TEST
# ============================================================

if __name__ == "__main__":

    print(
        "Stations:",
        len(get_all_stations())
    )

    print(
        "Trains:",
        len(load_trains())
    )

    print(
        "HWH:",
        find_station("HWH")
    )

    print(
        "NDLS:",
        find_station("NDLS")
    )

    print(
        "HWH → NDLS:",
        len(
            search_trains(
                "HWH",
                "NDLS"
            )
        )
    )