class PedestrianCounter:

    def __init__(self, trajectory, line_start, line_end):

        self.trajectory = trajectory

        self.line_start = line_start
        self.line_end = line_end

        self.in_count = 0
        self.out_count = 0

        # Stores the previous side of every tracker
        self.last_side = {}

    def get_side(self, point):
        """
        Returns:
            > 0 : one side of the line
            < 0 : other side of the line
            = 0 : exactly on the line
        """

        px, py = point

        ax, ay = self.line_start
        bx, by = self.line_end

        return (
            (bx - ax) * (py - ay)
            - (by - ay) * (px - ax)
        )

    def update(self, tracker_id):

        points = self.trajectory.get_points(tracker_id)

        if len(points) < 2:
            return

        previous = points[-2]
        current = points[-1]

        previous_side = self.get_side(previous)
        current_side = self.get_side(current)

        # First observation of this tracker
        if tracker_id not in self.last_side:
            self.last_side[tracker_id] = current_side
            return

        last = self.last_side[tracker_id]

        # Crossing from positive to negative
        if last > 0 and current_side < 0:
            self.in_count += 1

        # Crossing from negative to positive
        elif last < 0 and current_side > 0:
            self.out_count += 1

        # Update side for next frame
        self.last_side[tracker_id] = current_side