import math


class SpeedEstimator:

    def __init__(self,trajectory_manager):
        self.trajectory=trajectory_manager
        self.speeds={}
    def update(self,tracker_id,fps):
       points = self.trajectory.get_points(tracker_id)[-5:]
        # Need at least 5 points
       if len(points) < 2:
            self.speeds[tracker_id] = 0
            return

       total_distance = 0

        # Calculate distance between consecutive points
       for i in range(1, len(points)):

            old = points[i - 1]
            new = points[i]

            dx = new[0] - old[0]
            dy = new[1] - old[1]

            total_distance += math.hypot(dx, dy)

        # Average distance per frame
       average_distance = total_distance / (len(points) - 1)

        # Convert to pixels/second
       speed = average_distance * fps

       self.speeds[tracker_id] = speed   
    
    def get_speed(self, tracker_id):
        return self.speeds.get(tracker_id, 0)