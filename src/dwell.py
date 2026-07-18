import time

class DwellTimeMonitor:

    def __init__(self, zone_monitor, threshold=10):

        self.zone_monitor = zone_monitor

        self.threshold = threshold

        self.entry_times = {}

        self.dwell_times = {}

        self.alerts = set()

    def update(self, tracker_id, center):

        inside = self.zone_monitor.is_inside(center)

        if inside:

            if tracker_id not in self.entry_times:

                self.entry_times[tracker_id] = time.time()

            dwell = time.time() - self.entry_times[tracker_id]

            self.dwell_times[tracker_id] = dwell

            if dwell >= self.threshold:

                self.alerts.add(tracker_id)

        else:

            self.entry_times.pop(tracker_id, None)

            self.dwell_times.pop(tracker_id, None)

            self.alerts.discard(tracker_id)

    def get_dwell_time(self, tracker_id):

        return self.dwell_times.get(tracker_id, 0)
    
    def has_alert(self, tracker_id):

        return tracker_id in self.alerts