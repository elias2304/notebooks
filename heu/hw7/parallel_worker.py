class Point:
    def __init__(self, point_id, x, y):
        self.id = point_id
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.id}, {self.x}, {self.y})"

    def to_dict(self):
        return {"id": self.id, "x": self.x, "y": self.y}

    @classmethod
    def from_dict(cls, data):
        return cls(data["id"], data["x"], data["y"])

class Tour:
    def __init__(self, points):
        self.points = points.copy()

    def generate_random(self):
        import random
        random.shuffle(self.points)

    def total_distance(self):
        return sum(
            ((self.points[i].x - self.points[(i + 1) % len(self.points)].x)**2 +
             (self.points[i].y - self.points[(i + 1) % len(self.points)].y)**2)**0.5
            for i in range(len(self.points))
        )

def evaluate_individual(ind):
    return Tour(ind).total_distance()
