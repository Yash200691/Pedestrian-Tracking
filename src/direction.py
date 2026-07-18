class DirectionManager:

    def __init__(self, trajectory, threshold=15):
        self.trajectory = trajectory
        self.threshold = threshold

    def get_direction(self, tracker_id):

        points = self.trajectory.get_points(tracker_id)

        if len(points) < 2:
            return "STILL"

        if len(points) >= 5:
            start = points[-5]
        else:
            start = points[0]

        end = points[-1]

        dx = end[0] - start[0]
        dy = end[1] - start[1]

        if abs(dx) < self.threshold:
            dx = 0

        if abs(dy) < self.threshold:
            dy = 0

        horizontal = ""
        vertical = ""

        if dx > 0:
            horizontal = "RIGHT"
        elif dx < 0:
            horizontal = "LEFT"

        if dy > 0:
            vertical = "DOWN"
        elif dy < 0:
            vertical = "UP"

        if horizontal and vertical:
            return f"{vertical}-{horizontal}"

        if horizontal:
            return horizontal

        if vertical:
            return vertical

        return "STILL"