POINTS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


def compass(degrees):
    return POINTS[round(degrees / 45)]
