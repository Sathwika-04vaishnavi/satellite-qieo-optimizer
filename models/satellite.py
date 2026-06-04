import numpy as np

class Satellite:
    EARTH_RADIUS_KM = 6371.0

    def __init__(self, lat, lon, altitude_km):
        self.lat = lat
        self.lon = lon
        self.altitude_km = altitude_km
        self.coverage_radius_km = self.compute_coverage_radius()

    def compute_coverage_radius(self):
        R = self.EARTH_RADIUS_KM
        h = self.altitude_km
        return R * np.arccos(R / (R + h))

    def __repr__(self):
        return (f"Satellite(lat={self.lat}, lon={self.lon}, "
                f"alt={self.altitude_km}km, "
                f"coverage_radius={self.coverage_radius_km:.1f}km)")