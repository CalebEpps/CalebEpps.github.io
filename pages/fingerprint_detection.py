# TODO: Script From CS Assignment 4990 on Github :)

import dash
from dash import dcc, html, Input, Output, State, ALL, callback
import dash_bootstrap_components as dbc
import base64
import cv2
import numpy as np
import io
from PIL import Image
from io import BytesIO


from src.Fingerprints.c_describe import describe, __draw_minutiae
from src.Fingerprints.b_enhance import enhance
import os

from src.utils import capture_logs



def create_minutiae_legend():
    legend = np.ones((120, 250, 3), dtype=np.uint8) * 255  # white background

    # Ridge Ending
    cv2.rectangle(legend, (10, 10), (30, 30), (0, 0, 255), -1)  # red square
    cv2.putText(legend, "Ridge Ending", (40, 27),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)

    # Ridge Bifurcation
    cv2.rectangle(legend, (10, 50), (30, 70), (0, 255, 0), -1)  # green square
    cv2.putText(legend, "Ridge Bifurcation", (40, 67),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)

    # Direction Line
    cv2.line(legend, (10, 95), (30, 95), (0, 255, 255), 2)  # yellow line
    cv2.putText(legend, "Direction", (40, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)

    return legend

def cv2_to_base64(img):
    """Convert cv2/numpy image to base64 for Dash"""
    pil_img = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    buff = BytesIO()
    pil_img.save(buff, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buff.getvalue()).decode("utf-8")


fp_folder = "assets/fingerprints"
fp_images = [f for f in os.listdir(fp_folder) if f.endswith((".jpg"))]

carousel_items = [
    {"key": i, "src": f"/assets/fingerprints/{img}", "header": f"Fingerprint {i+1}"}
    for i, img in enumerate(fp_images)
]




# Start of Dash
dash.register_page(
    __name__,
    path="/fpdetect",
    name="Fingerprint Detection"
)

layout = dbc.Container([
    html.H1("Fingerprint Minutiae Analysis", className="text-center my-4"),

    dcc.Loading(
        id="loading-spinner",
        type="circle",  # options: "default", "circle", "dot", "cube"
        color="#a38cc6",  # lavender accent
        fullscreen=True,
        style={"background-color": "black", "width": "100%", "height": "100%"},        
        children=[

    dbc.Row([
        # Left column: upload + gallery
        dbc.Col([
            dcc.Upload(
                id="upload-fingerprint",
                children=html.Div([
                    "Drag and Drop or ",
                    html.A("Select a Fingerprint File (.png, .jpg, or .BMP)")
                ]),
                style={
                    "width": "100%", "height": "80px", "lineHeight": "80px",
                    "borderWidth": "1px", "borderStyle": "dashed",
                    "borderRadius": "5px", "textAlign": "center",
                    "margin": "10px"
                },
                multiple=False
            ),

            html.H2("OR Select a fingerprint"),

            # Gallery grid
            html.Div(
                id="gallery",
                children=[
                    html.Img(
                        src=f"/assets/fingerprints/{img}",
                        id={"type": "fp-thumb", "index": i},
                        className="thumb"
                    )
                    for i, img in enumerate(fp_images)
                ],
                style={"display": "flex", "flex-wrap": "wrap"}
            ),

            html.Div(id="selected-fingerprint", className="mt-3"),

            dbc.Button(
                "Analyze Fingerprint",
                id="analyze-btn",
                n_clicks=0,
                color="primary",
                className="mt-3"
            ),
        ], width=4),

        html.Img(id="selected_fp_img", style={"display": "none"}, src=None),

        # Right column: results
        dbc.Col([
            html.Div(id="results")
        ], width=8),
    ])

        ]
    ),



], fluid=True)

@callback(
    Output("gallery", "children"),
    Output("selected-fingerprint", "children"),
    Input({"type": "fp-thumb", "index": ALL}, "n_clicks"),
    State({"type": "fp-thumb", "index": ALL}, "id"),
    prevent_initial_call=True,
)
def highlight_selected(n_clicks_list, ids):
    if not n_clicks_list or all(v is None for v in n_clicks_list):
        # Default gallery, nothing selected
        gallery = [
            html.Img(src=f"assets/fingerprints/{img}", id={"type": "fp-thumb", "index": i}, className="thumb")
            for i, img in enumerate(fp_images)
        ]
        return gallery, "Click an image above."

    # Last clicked index
    clicked = [i for i, v in enumerate(n_clicks_list) if v]
    idx = clicked[-1] if clicked else None

    gallery = []
    for i, img in enumerate(fp_images):
        cls = "thumb selected" if i == idx else "thumb"
        gallery.append(html.Img(src=f"assets/fingerprints/{img}", id={"type": "fp-thumb", "index": i}, className=cls))

    selected = html.Div([
        html.H5(f"Selected: {fp_images[idx]}"),
        html.Img(id="selected_fp_img", src=f"assets/fingerprints/{fp_images[idx]}", style={"width": "250px"})
    ])

    return gallery, selected


@callback(
    Output("results", "children"),
    Input("analyze-btn", "n_clicks"),
    State("upload-fingerprint", "contents"),
    State("selected_fp_img", "src"),
    prevent_initial_call=True
)
def analyze_fingerprint(n_clicks, uploaded_file, fp_selection):

    if uploaded_file is None and fp_selection is None:
        return html.P("Please upload a fingerprint or select one first.", className="text-warning")
    
    if uploaded_file is None and fp_selection:
        img = np.array(Image.open(fp_selection))
    
    else:
        content_type, content_string = uploaded_file.split(",")
        decoded = base64.b64decode(content_string)   
        img = np.array(Image.open(io.BytesIO(decoded)).convert("L"))

      



    # Decode upload

    fp, fp_enhanced, mask = enhance(img, dark_ridges=True, view=False)

    img, ridge_endings, bifurcations = describe(fp_enhanced, mask, view=True)
    _, buffer = cv2.imencode(".png", img)
    encoded_overlay = base64.b64encode(buffer).decode("utf-8")
    edges_img = html.Img(src="data:image/png;base64," + encoded_overlay, 
                    style={"width": "50%", "height": "50%", "border": "1px solid #444"})
    



    original_img_w_minutiae = __draw_minutiae(fp, ridge_endings=ridge_endings, ridge_bifurcations=bifurcations, msg='All')
    _, buffer = cv2.imencode(".png", original_img_w_minutiae)
    encoded_overlay = base64.b64encode(buffer).decode("utf-8")
    original_img = html.Img(src="data:image/png;base64," + encoded_overlay, 
                    style={"width": "50%", "height": "50%", "border": "1px solid #444"})   


    legend_img = create_minutiae_legend()
    legend_b64 = cv2_to_base64(legend_img)    

    return html.Div([
        html.H3("Minutiae Legend"),
        html.Img(src=legend_b64, style={"border": "1px solid #ccc"}),
        html.H4("Results"),
        html.P(f"Ridge endings detected: {len(ridge_endings)}"),
        html.P(f"Bifurcations detected: {len(bifurcations)}"),        
        edges_img, 
        original_img,            
    ])
