import time

class WorkoutTimer:
    def __init__(self):
        self.start_time = time.time()

    def get_time(self):
        return int(time.time() - self.start_time)