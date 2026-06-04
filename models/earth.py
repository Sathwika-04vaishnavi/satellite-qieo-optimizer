import numpy as np

class Earth:
    RADIUS_KM = 6371.0

    def __init__(self, step=10):
        self.step = step
        self.points = self.generate_grid()

    def generate_grid(self):
        lats = np.arange(-90, 91, self.step)
        lons = np.arange(-180, 181, self.step)
        lat_grid, lon_grid = np.meshgrid(lats, lons)
        return np.column_stack([lat_grid.ravel(), lon_grid.ravel()])

    def total_points(self):
        return len(self.points)