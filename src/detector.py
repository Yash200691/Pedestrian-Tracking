from ultralytics import YOLO


class PedestrianDetector:

    def __init__(self, model_path="yolov8n.pt"):
        """
        Load the YOLO model once when the object is created.
        """
        self.model = YOLO(model_path)

    def detect(self, frame):
        """
        Perform object detection on a frame.

        Parameters:
            frame (numpy.ndarray)

        Returns:
            ultralytics.engine.results.Results
        """
        results = self.model(frame, verbose=False)
        return results[0]