class Smoother:
    def __init__(self, smooth_factor=5):
        self.prev_x = 0
        self.prev_y = 0
        self.smooth_factor = smooth_factor

    def smooth(self, x, y):
        curr_x = self.prev_x + (x - self.prev_x) / self.smooth_factor
        curr_y = self.prev_y + (y - self.prev_y) / self.smooth_factor
        self.prev_x, self.prev_y = curr_x, curr_y
        return curr_x, curr_y