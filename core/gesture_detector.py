import math

class GestureDetector:
    def find_distance(self, p1, p2, img):
        x1, y1 = p1[1], p1[2]
        x2, y2 = p2[1], p2[2]
        length = math.hypot(x2 - x1, y2 - y1)
        return length