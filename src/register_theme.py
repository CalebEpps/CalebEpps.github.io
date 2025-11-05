import plotly.graph_objects as go
import plotly.io as pio

def register_theme():
    """Register and set the global Plotly theme for the entire app."""
    purple_theme = go.layout.Template(
        layout=go.Layout(
            paper_bgcolor="rgba(30,25,40,0.95)",   # Figure background
            plot_bgcolor="rgba(20,15,30,0.9)",     # Plot area background
            font=dict(
                family="Inter, Segoe UI, sans-serif",
                color="#ddd",
                size=14
            ),
            title=dict(
                font=dict(color="#c6b4e2", size=20, family="Inter, Segoe UI, sans-serif"),
                x=0.5,  # center titles
                xanchor="center"
            ),
            legend=dict(
                bgcolor="rgba(0,0,0,0)",
                font=dict(color="#ddd")
            ),
            colorway=[
                "#a38cc6", "#c6b4e2", "#7a5c99", "#e0d7f5",
                "#9375b3", "#6b4d89", "#544267"
            ],
            xaxis=dict(
                gridcolor="rgba(100,100,120,0.3)",
                zerolinecolor="rgba(100,100,120,0.5)",
                color="#ccc"
            ),
            yaxis=dict(
                gridcolor="rgba(100,100,120,0.3)",
                zerolinecolor="rgba(100,100,120,0.5)",
                color="#ccc"
            )
        )
    )

    # Register and set as default
    pio.templates["purple_theme"] = purple_theme
    pio.templates.default = "purple_theme"