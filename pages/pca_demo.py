import dash
from dash import html, dcc, Input, Output, State
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.datasets import make_blobs, load_iris, load_digits

from src.PCA import pca
from src.utils import blank_figure

dash.register_page(
    __name__,
    path="/pca",
    name="PCA"
)

layout = html.Div([

    # Page Title
    html.Div([
        html.H2("Principal Component Analysis", className="section-title"),

        html.P(
        "Principal Component Analysis (PCA) is a statistical pre-processing technique that reduces complex, high-dimensional data "
        "into simpler patterns while maintaining the same or similar variance. In practice, it helps financial analysts detect risk trends"
        "across countless variables, marketers to segment customers and target advertisements more effectively by identifying hidden trends, "
        "and speeds up machine learning methods by reducing complexity. By cutting through irrelevant features, PCA "
        "is a powerful pre-processing technique for any large dataset."
        , className="page-intro")
    ], className="section"),

html.Div([
    html.H2("PCA: Formulas Explained", className="section-title"),

    # Step 1: Standardization
    html.Div([
        html.H3("1. Standardization", className="card-title"),
        dcc.Markdown(r"""
        Before applying PCA, features are often standardized so each contributes equally:

        $$
        z_{ij} = \frac{x_{ij} - \mu_j}{\sigma_j}
        $$

        - $$(x_{ij}$$): original value of feature $$(j$$) for observation $$(i$$)  
        - $$(\mu_j$$): mean of feature $$(j$$)  
        - $$(\sigma_j$$): standard deviation of feature $$(j$$)  
        - $$(z_{ij}$$): standardized feature value  
        """, mathjax=True, className="formula-text")
    ], className="card"),

    # Step 2: Covariance Matrix
    html.Div([
        html.H3("2. Covariance Matrix", className="card-title"),
        dcc.Markdown(r"""
        PCA uses the covariance matrix to measure how features vary together:

        $$
        \Sigma = \frac{1}{n-1} (X^\top X)
        $$

        - $$(X$$): standardized data matrix  
        - $$(\Sigma$$): covariance matrix showing relationships between features  
        """, mathjax=True, className="formula-text")
    ], className="card"),

    # Step 3: Eigen Decomposition
    html.Div([
        html.H3("3. Eigen Decomposition", className="card-title"),
        dcc.Markdown(r"""
        PCA finds directions of maximum variance by solving:

        $$
        \Sigma v = \lambda v
        $$

        - $$(v$$): eigenvector (principal component direction)  
        - $$(\lambda$$): eigenvalue (amount of variance explained by that component)  
        """, mathjax=True, className="formula-text")
    ], className="card"),

    # Step 4: Projection
    html.Div([
        html.H3("4. Projection Onto Principal Components", className="card-title"),
        dcc.Markdown(r"""
        Data is transformed into the new coordinate system:

        $$
        Z = X W
        $$

        - $$(X$$): standardized data matrix  
        - $$(W$$): matrix of selected eigenvectors (principal components)  
        - $$(Z$$): transformed dataset in reduced dimensions  
        """, mathjax=True, className="formula-text")
    ], className="card"),

    # Step 5: Explained Variance
    html.Div([
        html.H3("5. Explained Variance Ratio", className="card-title"),
        dcc.Markdown(r"""
        Each principal component explains a fraction of the total variance:

        $$
        \text{Variance Ratio}_k = \frac{\lambda_k}{\sum_j \lambda_j}
        $$

        - Helps decide how many components to keep  
        - A scree plot visualizes cumulative variance explained  
        """, mathjax=True, className="formula-text")
    ], className="card"),
], className="section"),
    

    # Controls Card
    html.Div([
        html.H3("Controls", className="card-title"),
        dcc.Dropdown(
            id="pca-dataset",
            options=[
                {"label": "Blobs", "value": "blobs"},
                {"label": "Iris Dataset", "value": "iris"},
                {"label": "Digits Dataset", "value": "digits"},
            ],
            value="blobs",
            clearable=False,
            className="dropdown-theme"
        ),
        html.Label("Number of Samples", className="control-label"),
        dcc.Slider(id="pca-n-samples", min=50, max=500, step=50, value=200),

        html.Label("Number of Components", className="control-label"),
        dcc.Slider(id="pca-n-components", min=1, max=3, step=1, value=2),

        dcc.Checklist(
            id="pca-standardize",
            options=[{"label": "Standardize", "value": "std"}],
            value=["std"],
            className="checklist-theme"
        ),

        html.Button("Run PCA", id="pca-btn", n_clicks=0, className="themed-btn")
    ], className="card section"),

    # Graphs
    html.Div([
        html.H2("Results", className="section-title"),

        html.Div([
            html.H3("Original Data", className="card-title"),
            dcc.Graph(id="pca-original-plot", figure=blank_figure("Original Data"))
        ], className="card"),

        html.Div([
            html.H3("PCA Projection", className="card-title"),
            dcc.Graph(id="pca-projected-plot", figure=blank_figure("Projected Data"))
        ], className="card"),

        html.Div([
            html.H3("Image Reconstruction (Digits Only)", className="card-title"),
            dcc.Graph(id="pca-reconstruction-plot", figure=blank_figure("Reconstruction"))
        ], className="card"),

        html.Div([
            html.H3("Explained Variance", className="card-title"),
            dcc.Graph(id="pca-variance-plot", figure=blank_figure("Explained Variance"))
        ], className="card"),
    ], className="section")
])


@dash.callback(
    Output("pca-original-plot", "figure"),
    Output("pca-projected-plot", "figure"),
    Output("pca-variance-plot", "figure"),
    Output("pca-reconstruction-plot", "figure"),
    Input("pca-btn", "n_clicks"),
    State("pca-dataset", "value"),
    State("pca-n-samples", "value"),
    State("pca-n-components", "value"),
    State("pca-standardize", "value"),
    prevent_initial_call=True
)
def run_pca(n_clicks, dataset_type, n_samples, n_components, std_flag):
    if dataset_type == "blobs":
        X, y = make_blobs(n_samples=n_samples, centers=3, n_features=3, random_state=42)
    elif dataset_type == "iris":
        iris = load_iris()
        X, y = iris.data, iris.target
    elif dataset_type == "digits":
        digits = load_digits()
        X, y = digits.data, digits.target


    standardize = "std" in std_flag
    if dataset_type == "digits":
        standardize = False
    feat, eigval, eigvec = pca(X, n_components=n_components, standardize=standardize)

    if dataset_type != "digits":
        fig_orig = px.scatter(x=X[:,0], y=X[:,1], color=y.astype(str),
                            title="Original Data (First 2 Dimensions)")
        
        fig_proj = px.scatter(x=feat[:, 0], y=feat[:,1] if n_components > 1 else np.zeros(len(feat)),
                            color=y.astype(str),
                            title=f"PCA Projection ({n_components} components)")
        
        variance_ratio = eigval / eigval.sum()

        fig_var = px.bar(x = np.arange(1, len(eigval)+1), y=variance_ratio,
                        labels={"x": "Principal Component", "y": "Explained Variance Ratio"},
                        title="Explained Variance Per Component")
        

        fig_recon = blank_figure()

        return fig_orig, fig_proj, fig_var, fig_recon
        
    else:
        # First digit's image
        original = X[0].reshape(8, 8)

        # Reconstruct
        pcs = eigvec[:, :n_components]
        scores = (X[0] @pcs) # Project
        recon = scores @ pcs.T # Back-Projection
        recon = recon.reshape(8, 8)

        fig_orig = px.imshow(original, color_continuous_scale="gray").update_layout(
            title="Original Digit (First Sample)"
        )

        fig_proj = px.scatter(x=feat[:, 0], y=feat[:, 1], color=y.astype(str),
                                   title="Digits PCA Projection (PC1 vs. PC2)")
        
        variance_ratio = eigval / eigval.sum()
        fig_var = px.bar(x=np.arange(1, len(eigval)+1), y=variance_ratio,
                              labels={"x": "Principal Component", "y": "Explained Variance Ratio"},
                              title="Explained Variance per Component")
        
        # Reconstructed image
        fig_recon = px.imshow(recon, color_continuous_scale="gray").update_layout(
            title=f"Reconstructed Digit with {n_components} PCs"
        )        

    
    
    
    
    return fig_orig, fig_proj, fig_var, fig_recon