import supervision as sv


class PedestrianTracker:

    def __init__(self):
        self.tracker = sv.ByteTrack()

    def update(self, detections):
        """
        Update ByteTrack using current detections.
        """
        return self.tracker.update_with_detections(detections)