def generate_color(track_id):
    """
    Generate a unique but consistent color for every ID.
    """

    return (
        int(track_id * 40) % 255,
        int(track_id * 80) % 255,
        int(track_id * 120) % 255,
    )