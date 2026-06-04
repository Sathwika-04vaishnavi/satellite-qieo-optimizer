import numpy as np

class CoverageEngine:
    EARTH_RADIUS_KM = 6371.0

    def compute_coverage(self, earth, satellites):
        covered = np.zeros(len(earth.points), dtype=bool)

        for sat in satellites:
            distances = self.great_circle_distance(
                earth.points[:, 0], earth.points[:, 1],
                sat.lat, sat.lon
            )
            covered |= (distances <= sat.coverage_radius_km)

        total = len(earth.points)
        covered_count = np.sum(covered)
        overlap = self.compute_overlap(earth, satellites)

        return {
            "covered_points": covered_count,
            "total_points": total,
            "coverage_fraction": covered_count / total,
            "coverage_percent": 100 * covered_count / total,
            "overlap_fraction": overlap
        }

    def great_circle_distance(self, lat1, lon1, lat2, lon2):
        R = self.EARTH_RADIUS_KM
        lat1, lon1 = np.radians(lat1), np.radians(lon1)
        lat2, lon2 = np.radians(lat2), np.radians(lon2)
        return R * np.arccos(
            np.clip(
                np.sin(lat1)*np.sin(lat2) +
                np.cos(lat1)*np.cos(lat2)*np.cos(lon1 - lon2),
                -1.0, 1.0
            )
        )

    def compute_overlap(self, earth, satellites):
        cover_count = np.zeros(len(earth.points), dtype=int)

        for sat in satellites:
            distances = self.great_circle_distance(
                earth.points[:, 0], earth.points[:, 1],
                sat.lat, sat.lon
            )
            cover_count += (distances <= sat.coverage_radius_km).astype(int)

        overlapping = np.sum(cover_count > 1)
        return overlapping / len(earth.points)