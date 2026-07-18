import cv2
import supervision as sv

from detector import PedestrianDetector
from heatmap import HeatmapGenerator
from tracker import PedestrianTracker
from visualizer import Visualizer
from trajectory import TrajectoryManager
from speed import SpeedEstimator
from counter import PedestrianCounter
from zone import ZoneMonitor
from dwell import DwellTimeMonitor
from direction import DirectionManager

video_path = "input/sample2.mov"
detector = PedestrianDetector()
tracker = PedestrianTracker()
trajectory = TrajectoryManager()
direction = DirectionManager(trajectory)
speed_estimator = SpeedEstimator(trajectory)
counter = PedestrianCounter(trajectory, line_start=(100, 250), line_end=(700, 250))
zone_monitor = ZoneMonitor()
visualizer = Visualizer()
dwell = DwellTimeMonitor(
    zone_monitor,
    threshold=10
)

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Unable to open video.")
    exit()

ret, frame = cap.read()

if not ret:
    print("Cannot read first frame.")
    exit()

height, width = frame.shape[:2]

heatmap = HeatmapGenerator(width, height)

# Rewind video to the beginning
cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

cv2.namedWindow("Pedestrian Tracking", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Pedestrian Tracking", 1000, 700)

fps = cap.get(cv2.CAP_PROP_FPS)
frame_count = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = detector.detect(frame)

    detections = sv.Detections.from_ultralytics(results)

    tracked = tracker.update(detections)

    for detection in tracked:

        xyxy = detection[0]
        class_id = detection[3]
        tracker_id = detection[4]
        confidence = detection[2]

        if confidence < 0.30:
            continue

        if class_id != 0:
            continue

        x1, y1, x2, y2 = map(int, xyxy)

        width = x2 - x1
        height = y2 - y1

        if width < 25 or height < 40:
                continue

        trajectory.update(tracker_id, xyxy)

        speed_estimator.update(
            tracker_id,
            fps
        )

        center = (
        (x1 + x2) // 2,
        (y1 + y2) // 2
    )

        counter.update(tracker_id)
        heatmap.update(center)
        dwell.update(
            tracker_id,
            center
        )

    frame = visualizer.draw(frame, tracked, trajectory, speed_estimator, counter, zone_monitor, dwell,direction)

    heat = heatmap.render()

    output = cv2.addWeighted(
            frame,
            0.85,
            heat,
            0.15,
            0
    )

    display = cv2.resize(output if 'output' in locals() else frame, (960, 540))

    cv2.imshow("Pedestrian Tracking", display)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()

cv2.destroyAllWindows()