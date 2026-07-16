import cv2
import numpy as np


class ZoneMonitor:

    def __init__(self):

        self.zone = np.array([

            [250,200],

            [700,200],

            [700,500],

            [250,500]

        ], dtype=np.int32)
    
    def is_inside(self, point):

        result = cv2.pointPolygonTest(

        self.zone,

        point,

        False

    )

        return result >= 0