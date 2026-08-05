from math import atan2, cos, radians, sin, sqrt

EARTH_RADIUS_KM = 6371


def haversine_distance(
    lat1: float,
    lng1: float,
    lat2: float,
    lng2: float,
) -> float:

    lat1 = radians(lat1)
    lng1 = radians(lng1)

    lat2 = radians(lat2)
    lng2 = radians(lng2)

    delta_lat = lat2 - lat1
    delta_lng = lng2 - lng1

    a = (
        sin(delta_lat / 2) ** 2
        + cos(lat1)
        * cos(lat2)
        * sin(delta_lng / 2) ** 2
    )

    c = 2 * atan2(
        sqrt(a),
        sqrt(1 - a),
    )

    return EARTH_RADIUS_KM * c