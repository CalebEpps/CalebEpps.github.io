import plotly.graph_objects as go
import io
import sys

def capture_logs(func, *args, **kwargs):
    buffer = io.StringIO()
    sys_stdout = sys.stdout
    sys.stdout = buffer
    try:
        result = func(*args, **kwargs)
    finally:
        sys.stdout = sys_stdout
    logs = buffer.getvalue().splitlines()
    return result, logs

def blank_figure(title=""):
    fig = go.Figure()
    fig.update_layout(
        title=title,
        paper_bgcolor="rgba(30,25,40,0.95)",
        plot_bgcolor="rgba(20,15,30,0.9)",
        font=dict(color="#ddd", family="Inter, Segoe UI, sans-serif"),
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
    )
    return fig