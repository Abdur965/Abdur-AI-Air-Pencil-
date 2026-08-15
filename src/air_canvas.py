import cv2
import numpy as np


class AirCanvas:

    def __init__(
        self,
        width,
        height,
        brush_size=8
    ):

        self.width = width
        self.height = height

        self.canvas = np.zeros(
            (height, width, 3),
            dtype=np.uint8
        )

        self.previous_point = None

        self.color = (255, 0, 255)

        self.brush_size = brush_size

    # -----------------------------------------
    # SET COLOR
    # -----------------------------------------

    def set_color(self, color):

        self.color = color

    # -----------------------------------------
    # SET BRUSH SIZE
    # -----------------------------------------

    def set_brush_size(self, size):

        self.brush_size = size

    # -----------------------------------------
    # DRAW
    # -----------------------------------------

    def draw(self, x, y):

        if self.previous_point is not None:

            previous_x, previous_y = (
                self.previous_point
            )

            cv2.line(
                self.canvas,
                (previous_x, previous_y),
                (x, y),
                self.color,
                self.brush_size,
                cv2.LINE_AA
            )

        self.previous_point = (x, y)

    # -----------------------------------------
    # ERASE
    # -----------------------------------------

    def erase(self, x, y):

        if self.previous_point is not None:

            previous_x, previous_y = (
                self.previous_point
            )

            cv2.line(
                self.canvas,
                (previous_x, previous_y),
                (x, y),
                (0, 0, 0),
                self.brush_size * 5,
                cv2.LINE_AA
            )

        self.previous_point = (x, y)

    # -----------------------------------------
    # RESET PREVIOUS POINT
    # -----------------------------------------

    def reset_point(self):

        self.previous_point = None

    # -----------------------------------------
    # CLEAR CANVAS
    # -----------------------------------------

    def clear(self):

        self.canvas[:] = 0

        self.reset_point()

    # -----------------------------------------
    # SAVE
    # -----------------------------------------

    def save(self, filename):

        cv2.imwrite(
            filename,
            self.canvas
        )