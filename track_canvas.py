"""
track_canvas.py — Plotly renderer
Matches the reference UI: hollow circuit line, colored speed/RPM telemetry boxes.
"""

import numpy as np
import plotly.graph_objects as go
import pandas as pd

COMPOUND_COLORS = {
    "SOFT": "#e8002d", "MEDIUM": "#ffd600", "HARD": "#ffffff",
    "INTERMEDIATE": "#39b54a", "WET": "#0067ff", "UNKNOWN": "#888888",
}

def build_track_figure(
    track_x: np.ndarray, track_y: np.ndarray,
    current_telemetry: pd.DataFrame,
    highlighted_driver: str | None = None,
    height: int = 700,
) -> go.Figure:
    """
    Reference UI Match:
    - Track is a hollow outline with gradient colors indicating speed zones (simulated via green/yellow/red).
    - Black background.
    - Large car labels.
    """
    fig = go.Figure()

    all_x = track_x
    all_y = track_y
    if not current_telemetry.empty:
        all_x = np.concatenate([track_x, current_telemetry["X"].dropna().values])
        all_y = np.concatenate([track_y, current_telemetry["Y"].dropna().values])

    x_min, x_max = np.nanmin(all_x), np.nanmax(all_x)
    y_min, y_max = np.nanmin(all_y), np.nanmax(all_y)
    xr = x_max - x_min + 1e-9; yr = y_max - y_min + 1e-9

    def nx(v): return (v - x_min) / xr
    def ny(v): return (v - y_min) / yr

    tx = nx(track_x)
    ty = ny(track_y)

    # Hollow circuit track styling matching reference image (Yellow/Orange gradient proxy)
    fig.add_trace(go.Scatter(
        x=tx, y=ty,
        mode="lines",
        line=dict(color="#B8860B", width=8), # Dark Goldenrod matching reference
        showlegend=False, hoverinfo="skip"
    ))
    fig.add_trace(go.Scatter(
        x=tx, y=ty,
        mode="lines",
        line=dict(color="#000000", width=4), # Hollow inner
        showlegend=False, hoverinfo="skip"
    ))

    # Cars
    if not current_telemetry.empty:
        for _, car in current_telemetry.iterrows():
            drv = car["Driver"]
            cx = nx(car["X"])
            cy = ny(car["Y"])
            
            # Simple text annotation matching reference
            fig.add_trace(go.Scatter(
                x=[cx], y=[cy], mode="markers+text",
                marker=dict(size=14, color="#ffffff", line=dict(width=1, color="#000")),
                text=[drv], textposition="middle right",
                textfont=dict(color="#ffffff", size=10, family="Inter"),
                showlegend=False, hoverinfo="skip", name=drv
            ))

    fig.update_layout(
        paper_bgcolor="#000000", plot_bgcolor="#000000",
        margin=dict(l=0, r=0, t=0, b=0), height=height,
        xaxis=dict(visible=False, range=[-0.1, 1.1]),
        yaxis=dict(visible=False, range=[-0.1, 1.1], scaleanchor="x", scaleratio=1),
        dragmode=False, transition=dict(duration=200) # Fast transition for 1Hz
    )
    return fig

def build_empty_track_figure(height: int=700) -> go.Figure:
    fig = go.Figure()
    fig.update_layout(
        paper_bgcolor="#000000", plot_bgcolor="#000000",
        margin=dict(l=0, r=0, t=0, b=0), height=height,
        xaxis=dict(visible=False), yaxis=dict(visible=False)
    )
    return fig
