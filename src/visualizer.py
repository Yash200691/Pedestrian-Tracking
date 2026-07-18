import cv2
from utils import generate_color

class Visualizer:
      
    def draw(self, frame, tracked_detections,trajectory, speed_estimator, counter, zone_monitor, dwell,direction_manager):

        cv2.line(
                frame,
                counter.line_start,
                counter.line_end,
                (0, 0, 255),
                2
            )
        cv2.polylines(
                    frame,
                    [zone_monitor.zone],
                    True,
                    (255, 0, 0),
                    2
        ) 

        cv2.putText(
                frame,
                f"IN : {counter.in_count}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
)
        cv2.putText(
                frame,
                f"OUT : {counter.out_count}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
)


        for detection in tracked_detections:

            xyxy = detection[0]
            confidence = detection[2]
            class_id = detection[3]
            tracker_id = detection[4]

            if class_id != 0:
                continue
            
            if dwell.has_alert(tracker_id):

                color = (0,0,255)
            else:
                color = generate_color(int(tracker_id))
            x1, y1, x2, y2 = map(int, xyxy)
            center = ((x1 + x2) // 2, (y1 + y2) // 2)

            inside = zone_monitor.is_inside(center)

            if inside:
                color = (0, 0, 255) 

            points = trajectory.get_points(tracker_id)

            # Draw trajectory
            for i in range(1, len(points)):

                cv2.line(
                    frame,
                    points[i - 1],
                    points[i],
                    color,
                    2
                )

            # Draw rectangle
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )
            speed=speed_estimator.get_speed(tracker_id)
            # Draw label
            label = f"ID {tracker_id} | {speed:.1f}px/sec"

            if inside:
                label += " | ALERT"

            direction = direction_manager.get_direction(tracker_id)
            label += f" | {direction}"

        cv2.putText(
                frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

        return frame