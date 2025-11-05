# TODO: Script From CS Assignment 4990 on Github :)

import dash
from dash import dcc, html, Input, Output, State
import dash_bootstrap_components as dbc
import base64
import cv2
import numpy as np
import io
from PIL import Image


from src.Fingerprints.c_describe import describe

# Start of Dash
dash.register_page(
    __name__,
    path="/fpdetect",
    name="Fingerprint Detection"
)

layout = dbc.Container([
    html.H1("Fingerprint Minutiae Analysis", className="text-center my-4"),

    dbc.Row([
        dbc.Col([
            dcc.Upload(
                id="upload-fingerprint",
                children=html.Div([
                    "Drag and Drop or ",
                    html.A("Select a Fingerprint File (.png, .jpg)")
                ]),
                style={
                    "width": "100%", "height": "80px", "lineHeight": "80px",
                    "borderWidth": "1px", "borderStyle": "dashed",
                    "borderRadius": "5px", "textAlign": "center",
                    "margin": "10px"
                },
                multiple=False
            ),
            html.Button("Analyze Fingerprint", id="analyze-btn", n_clicks=0, 
                        className="btn btn-primary mt-3"),
        ], width=4),

        dbc.Col([
            html.Div(id="results")
        ], width=8),
    ])
], fluid=True)


@dash.callback(
    Output("results", "children"),
    Input("analyze-btn", "n_clicks"),
    State("upload-fingerprint", "contents"),
    prevent_initial_call=True
)
def analyze_fingerprint(n_clicks, uploaded_file):
    if uploaded_file is None:
        return html.P("Please upload a fingerprint first.", className="text-warning")

    # Decode upload
    content_type, content_string = uploaded_file.split(",")
    decoded = base64.b64decode(content_string)
    img = np.array(Image.open(io.BytesIO(decoded)).convert("L"))

    # For now, assume full image mask (all ones)
    mask = np.ones_like(img, dtype=np.uint8)

    # Run minutiae detection
    ridge_endings, bifurcations = describe(img, mask, view=False)

    # Visualization overlay
    overlay = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    for (x, y, angle) in ridge_endings:
        cv2.circle(overlay, (int(x), int(y)), 4, (0, 0, 255), -1)  # red dot
    for (x, y, angle) in bifurcations:
        cv2.drawMarker(overlay, (int(x), int(y)), (0, 255, 0), 
                       markerType=cv2.MARKER_TRIANGLE_UP, markerSize=10, thickness=2)

    # Encode to display
    _, buffer = cv2.imencode(".png", overlay)
    encoded_overlay = base64.b64encode(buffer).decode("utf-8")

    return html.Div([
        html.H4("Results"),
        html.Img(src="data:image/png;base64," + encoded_overlay, 
                 style={"width": "100%", "border": "1px solid #444"}),
        html.P(f"Ridge endings detected: {len(ridge_endings)}"),
        html.P(f"Bifurcations detected: {len(bifurcations)}"),
    ])
