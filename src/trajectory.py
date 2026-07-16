class TrajectoryManager:

    def __init__(self,max_history=10):

        self.history={}

        self.max_history=max_history

    def update(self,tracker_id,box):

        x1,y1,x2,y2=map(int,box)

        center=((x1+x2)//2,(y1+y2)//2)

        if tracker_id not in self.history:

            self.history[tracker_id]=[]

        self.history[tracker_id].append(center)

        if len(self.history[tracker_id])>self.max_history:

            self.history[tracker_id].pop(0)

    def get_points(self, tracker_id):
        return self.history.get(tracker_id, [])