POINTS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


def compass(degrees):
    """Wind direction in degrees -> one of 8 compass points."""
    return POINTS[round(degrees / 45) % 8]
