import plotly.graph_objects as go
import numpy as np

class GlobeVisualizer:

    def plot(self, earth, satellites, engine):
        result = engine.compute_coverage(earth, satellites)
        covered_mask = self._get_covered_mask(earth, satellites, engine)

        covered_pts = earth.points[covered_mask]
        uncovered_pts = earth.points[~covered_mask]

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=uncovered_pts[:, 1],
            y=uncovered_pts[:, 0],
            mode='markers',
            marker=dict(size=5, color='gray', opacity=0.4),
            name='Uncovered'
        ))

        fig.add_trace(go.Scatter(
            x=covered_pts[:, 1],
            y=covered_pts[:, 0],
            mode='markers',
            marker=dict(size=5, color='cyan', opacity=0.8),
            name='Covered'
        ))

        sat_lats = [s.lat for s in satellites]
        sat_lons = [s.lon for s in satellites]
        fig.add_trace(go.Scatter(
            x=sat_lons,
            y=sat_lats,
            mode='markers',
            marker=dict(size=14, color='red', symbol='star'),
            name='Satellites'
        ))

        fig.update_layout(
            title=dict(
                text=(
                    f"Satellite Coverage — "
                    f"{result['coverage_percent']:.1f}% covered | "
                    f"{len(satellites)} satellites | "
                    f"Overlap: {result['overlap_fraction']*100:.1f}%"
                ),
                x=0.5,
                font=dict(color='white', size=16)
            ),
            xaxis=dict(
                title='Longitude',
                range=[-180, 180],
                gridcolor='rgb(50,50,50)',
                color='white'
            ),
            yaxis=dict(
                title='Latitude',
                range=[-90, 90],
                gridcolor='rgb(50,50,50)',
                color='white'
            ),
            paper_bgcolor='rgb(15, 15, 25)',
            plot_bgcolor='rgb(20, 20, 35)',
            font=dict(color='white'),
            legend=dict(
                bgcolor='rgba(255,255,255,0.1)',
                bordercolor='white',
                borderwidth=1
            ),
            width=1200,
            height=700
        )

        output_path = "coverage_map.html"
        fig.write_html(output_path)
        print(f"\nMap saved → open coverage_map.html from your Desktop folder")
        fig.show()

    def plot_convergence(self, ga_scores, qieo_scores):
        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=list(range(len(ga_scores))),
            y=ga_scores,
            mode='lines',
            name='Genetic Algorithm',
            line=dict(color='orange', width=2)
        ))

        fig.add_trace(go.Scatter(
            x=list(range(len(qieo_scores))),
            y=qieo_scores,
            mode='lines',
            name='QIEO',
            line=dict(color='cyan', width=2)
        ))

        fig.update_layout(
            title=dict(
                text="Convergence: GA vs QIEO — Fitness over Generations",
                x=0.5,
                font=dict(color='white', size=16)
            ),
            xaxis=dict(
                title='Generation',
                gridcolor='rgb(50,50,50)',
                color='white'
            ),
            yaxis=dict(
                title='Best Fitness Score',
                gridcolor='rgb(50,50,50)',
                color='white'
            ),
            paper_bgcolor='rgb(15, 15, 25)',
            plot_bgcolor='rgb(20, 20, 35)',
            font=dict(color='white'),
            legend=dict(
                bgcolor='rgba(255,255,255,0.1)',
                bordercolor='white',
                borderwidth=1
            ),
            width=1000,
            height=500
        )

        output_path = "convergence_chart.html"
        fig.write_html(output_path)
        print(f"Convergence chart saved → {output_path}")
        fig.show()

    def _get_covered_mask(self, earth, satellites, engine):
        covered = np.zeros(len(earth.points), dtype=bool)
        for sat in satellites:
            distances = engine.great_circle_distance(
                earth.points[:, 0], earth.points[:, 1],
                sat.lat, sat.lon
            )
            covered |= (distances <= sat.coverage_radius_km)
        return covered