import cv2
import numpy as np


class HeatmapGenerator:

    def __init__(self, width, height):

        self.width = width
        self.height = height

        self.heatmap = np.zeros(
            (height, width),
            dtype=np.float32
        )

    def update(self, center):

        x, y = center

        if 0 <= x < self.width and 0 <= y < self.height:

            self.heatmap[y, x] += 1

    def render(self):

        # Smooth the density map
        blurred = cv2.GaussianBlur(
            self.heatmap,
            (0, 0),
            sigmaX=25,
            sigmaY=25
        )

        normalized = cv2.normalize(
            blurred,
            None,
            0,
            255,
            cv2.NORM_MINMAX
        )

        normalized = normalized.astype(np.uint8)

        colored = cv2.applyColorMap(
            normalized,
            cv2.COLORMAP_JET
        )

        return colored