import dash
from dash import html, dcc, Input, Output, State
import plotly.graph_objects as go
import numpy as np
from sklearn.datasets import make_blobs, make_moons, make_circles
from src.NaiveBayes import NaiveBayes

from src.utils import blank_figure



dash.register_page(
    __name__,
    path="/bayes",
    name="Bayes Classifier"
)

# TODO: Display Accuracy on page as well.
# TODO: Additional Classification Methods
layout = html.Div([
html.Div([

    # Page Title + Intro
    html.Div([
        html.H2("Naive Bayes Classification", className="section-title"),
        html.P(
            "Naive Bayes is a fast, probabilistic classification method based on Bayes’ Theorem. "
            "Despite its simplicity, it is widely used in the real world: powering spam filters, "
            "detecting fraudulent transactions in finance, and analyzing sentiment in customer reviews. "
            "Because it can handle noisy, high-dimensional data with efficiency, it remains a strong choice "
            "for real-time predictions in business applications where speed and scalability matter."
        , className="page-intro"),
    ], className="section"),

    html.H2("Naive Bayes Formulas", className="section-title"),
    html.Div([
        html.H3("Bayes’ Theorem", className="card-title"),
        dcc.Markdown(r"""
        $$
        P(A|B) = \frac{P(B|A) \, P(A)}{P(B)}
        $$
        - **Posterior** \\(P(A|B)\\): probability of class given the evidence  
        - **Likelihood** \\(P(B|A)\\): probability of evidence if class is true  
        - **Prior** \\(P(A)\\): probability of class before seeing evidence  
        - **Evidence** \\(P(B)\\): total probability of the evidence
        """, mathjax=True, className="formula-text")
    ], className="card"),

    html.Div([
        html.H3("Naive Bayes Classifier", className="card-title"),
        dcc.Markdown(r"""
        $$
        P(C_k | x_1, ..., x_n) =
        \frac{P(C_k) \prod_{i=1}^n P(x_i | C_k)}{P(x_1, ..., x_n)}
        $$
        - \\(C_k\\): a possible class label (e.g., spam, not spam)  
        - \\(x_i\\): input features  
        - Assumes features are independent given the class
        """, mathjax=True, className="formula-text")
    ], className="card"),

    html.Div([
        html.H3("Classification Rule", className="card-title"),
        dcc.Markdown(r"""
        $$
        \hat{y} = \arg\max_{C_k} \, P(C_k) \prod_{i=1}^n P(x_i | C_k)
        $$
        - Predict the class with the **highest probability**  
        - Denominator is ignored because it is constant across classes
        """, mathjax=True, className="formula-text")
    ], className="card"),

], className="section"),

    # Controls Card
    html.Div([
        html.H2("Bayesian Classifcation Simulation", className="section-title"),
        html.H3("Controls", className="card-title"),

        html.Label("Choose Dataset:", className="control-label"),
        dcc.Dropdown(
            id="dataset-type",
            options=[
                {"label": "Blobs", "value": "blobs"},
                {"label": "Moons", "value": "moons"},
                {"label": "Circles", "value": "circles"},
            ],
            value="blobs",
            clearable=False,
            className="dropdown-theme"
        ),

        html.Label("Number of Samples", className="control-label"),
        dcc.Slider(
            id="n-samples", min=50, max=500, step=50, value=200,
            marks={i: str(i) for i in range(50, 501, 100)}
        ),

        html.Label("Noise Level", className="control-label"),
        dcc.Slider(
            id="noise", min=0, max=1, step=0.05, value=0.2,
            marks={0: "0", 0.5: "0.5", 1: "1"}
        ),

        html.Button("Generate & Train", id="gen-train-btn", n_clicks=0, className="themed-btn"),
    ], className="card section"),

    # Results Section
    html.Div([
        html.H2("Results", className="section-title"),
        html.Div([
            html.H3("Decision Boundary", className="card-title"),
            dcc.Graph(id="classifier-plot", figure=blank_figure("Classification Results"))
        ], className="card")
    ], className="section"),
])

@dash.callback(
    Output("classifier-plot", "figure"),
    Input("gen-train-btn", "n_clicks"),
    State("dataset-type", "value"),
    State("n-samples", "value"),
    State("noise", "value"),
    prevent_initial_call=True
)
def update_plot(n_clicks, dataset_type, n_samples, noise):
    if dataset_type == "blobs":
        X, y = make_blobs(n_samples=n_samples, centers=2, cluster_std=2.0, random_state=42)
    elif dataset_type == "moons":
        X, y = make_moons(n_samples=n_samples, noise=noise, random_state=42)
    elif dataset_type == "circles":
        X, y = make_circles(n_samples=n_samples, noise=noise, factor=0.5, random_state=42)

    classifier = NaiveBayes()
    classifier.fit(X, y)
    
    # Build meshgrid for decision boundary
    x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    xx, yy = np.meshgrid(
        np.linspace(x_min, x_max, 200),
        np.linspace(y_min, y_max, 200)
    )
    grid = np.c_[xx.ravel(), yy.ravel()]
    Z = classifier.predict(grid)
    Z = Z.reshape(xx.shape)

    fig = blank_figure()

    fig.add_trace(go.Contour(
        x=np.linspace(x_min, x_max, 200),
        y=np.linspace(y_min, y_max, 200),
        z=Z,
        showscale=False,
        colorscale="RdBu",
        opacity=0.3,
        contours=dict(start=0, end=1, size=1)
    ))

    fig.add_trace(go.Scatter(
        x=X[:, 0], y=X[:, 1],
        mode="markers",
        marker=dict(color=y, size=9,  colorscale="RdBu", line=dict(width=1, color="black")),
        name="Training Data"
    ))

    fig.update_layout(
        title=f"Dataset: {dataset_type} | Samples: {n_samples} | Noise: {noise}",
        xaxis_title="Feature 1",
        yaxis_title="Feature 2"
    )
    
    return fig
