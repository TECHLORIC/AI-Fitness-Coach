class RepCounter:
    def __init__(self, down_threshold, up_threshold):
        self.counter = 0
        self.stage = None
        self.down_threshold = down_threshold
        self.up_threshold = up_threshold

    def update(self, angle):
        if angle > self.down_threshold:
            self.stage = "Down"

        if angle < self.up_threshold and self.stage == "Down":
            self.stage = "Up"
            self.counter += 1

        return self.counter, self.stage