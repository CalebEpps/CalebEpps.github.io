import dash
from dash import html, dcc, Input, Output, State
import numpy as np
import plotly.graph_objects as go
from sklearn.datasets import make_blobs, make_moons, load_sample_image
from sklearn.metrics import adjusted_rand_score
from skimage.transform import resize
import io
from PIL import Image

from src.KMeans import KMeans
from src.utils import blank_figure


dash.register_page(
    __name__,
    path="/kmeans",
    name="KMeans Clustering"
)

layout = html.Div([

    # Page Title + Intro
    html.Div([
        html.H2("KMeans Clustering", className="section-title"),
        html.P(
            "KMeans is one of the most widely used clustering algorithms in data science. It finds natural groupings "
            "in datasets, revealing patterns that aren’t immediately obvious. Businesses apply KMeans to customer "
            "segmentation for targeted marketing, anomaly detection in finance, and operational efficiency insights "
            "by grouping similar behaviors. In computer vision, it is also used for image compression and color "
            "quantization, reducing storage costs while retaining visual quality. You can see an example of this compression below."
        , className="page-intro"),
    ], className="section"),


html.Div([
    html.H2("KMeans: Formulas Explained", className="section-title"),

    # Step 1: Initialization
    html.Div([
        html.H3("1. Initialization", className="card-title"),
        dcc.Markdown(r"""
        The algorithm begins by selecting $K$ initial cluster centroids (randomly or using heuristics like k-means++).

        - $K$: number of clusters chosen by the user  
        - Centroids: initial guesses of cluster centers  
        """, mathjax=True, className="formula-text")
    ], className="card"),

    # Step 2: Assignment Step
    html.Div([
        html.H3("2. Assignment Step", className="card-title"),
        dcc.Markdown(r"""
        Each data point $x_i$ is assigned to the cluster with the closest centroid:

        $$
        c_i = \arg\min_{k \in \{1, \dots, K\}} \; \| x_i - \mu_k \|^2
        $$

        - $c_i$: cluster assignment of point $x_i$  
        - $\mu_k$: centroid of cluster $k$  
        - $\| x_i - \mu_k \|^2$: squared Euclidean distance between point and centroid  
        """, mathjax=True, className="formula-text")
    ], className="card"),

    # Step 3: Update Step
    html.Div([
        html.H3("3. Update Step", className="card-title"),
        dcc.Markdown(r"""
        After assignment, centroids are updated to be the mean of all points in the cluster:

        $$
        \mu_k = \frac{1}{N_k} \sum_{i: c_i = k} x_i
        $$

        - $\mu_k$: new centroid of cluster $k$  
        - $N_k$: number of points assigned to cluster $k$  
        - $x_i$: points in cluster $k$  
        """, mathjax=True, className="formula-text")
    ], className="card"),

    # Step 4: Objective Function
    html.Div([
        html.H3("4. Objective Function", className="card-title"),
        dcc.Markdown(r"""
        KMeans minimizes the sum of squared distances (inertia):

        $$
        J = \sum_{k=1}^{K} \sum_{i: c_i = k} \| x_i - \mu_k \|^2
        $$

        - $J$: objective function (inertia)  
        - Smaller $J$ means tighter, more compact clusters  
        """, mathjax=True, className="formula-text")
    ], className="card"),

    # Step 5: Convergence
    html.Div([
        html.H3("5. Convergence", className="card-title"),
        dcc.Markdown(r"""
        The algorithm alternates between **assignment** and **update** until:

        - Centroids stop changing significantly, OR  
        - A maximum number of iterations is reached  

        This produces stable cluster partitions of the dataset.  
        """, mathjax=True, className="formula-text")
    ], className="card"),
], className="section"),



    # Controls Card
    html.Div([

        html.H2("KMeans Clustering Example", className="section-title"),


        html.H3("Controls", className="card-title"),

        dcc.Dropdown(
            id="kmeans-dataset",
            options=[
                {"label": "Blobs", "value": "blobs"},
                {"label": "Moons", "value": "moons"},
            ],
            value="blobs",
            clearable=False,
            className="dropdown-theme"
        ),

        html.Label("Number of Samples", className="control-label"),
        dcc.Slider(id="kmeans-n-samples", min=50, max=500, step=50, value=200,
                   marks={i: str(i) for i in range(50, 501, 100)}),

        html.Label("Number of Clusters (K)", className="control-label"),
        dcc.Slider(id="kmeans-k", min=2, max=10, step=1, value=3,
                   marks={i: str(i) for i in range(2, 11)}),

        html.Label("Number of Dataset Centers", className="control-label"),
        dcc.Slider(id="dataset-centers", min=1, max=30, step=3, value=3,
                   marks={i: str(i) for i in range(1, 31, 5)}),

        html.Button("Run KMeans", id="kmeans-btn", n_clicks=0, className="themed-btn"),
    ], className="card section"),

    # Results
    html.Div([
        html.H2("Results", className="section-title"),

        html.Div(id="kmeans-ari", className="metric-text"),

        html.Div([
            html.H3("Cluster Results", className="card-title"),
            dcc.Graph(id="kmeans-plot", figure=blank_figure("Clusters"))
        ], className="card"),

        html.Div([
        html.H2("Image Compression Example", className="section-title"),

            dcc.Loading(
                id="loading-overlay",
                type="circle",
                color="purple",
                children=[
                    html.Label("Compression Amount", className="control-label"),
                    dcc.Slider(
                        id="kmeans-image-k",
                        min=2, max=64, step=4, value=32,
                        marks={2: "2", 8: "8", 16: "16", 32: "32", 64: "64"}
                    ),
                    html.Button("Compress Image", id="kmeans-image-btn", n_clicks=0, className="themed-btn"),

                    html.Div([
                        dcc.Graph(id="kmeans-original-image", figure=blank_figure("Original Image")),
                        dcc.Graph(id="kmeans-compressed-image", figure=blank_figure("Compressed Image")),
                    ], className="card"),

                    html.Div(id="img-size-text", className="metric-text")
                ],
            ),
            html.H3("KMeans Image Compression", className="card-title"),

        ], className="card"),
    ], className="section"),
])


@dash.callback(
    Output("kmeans-plot", "figure"),
    Output("kmeans-ari", "children"),
    Input("kmeans-btn", "n_clicks"),
    State("kmeans-dataset", "value"),
    State("kmeans-n-samples", "value"),
    State("dataset-centers", "value"),
    State("kmeans-k", "value"),
    prevent_initial_call=True
)
def run_kmeans(n_clicks, dataset_type, n_samples, centers, k):
    if dataset_type == "blobs":
        X, y_true = make_blobs(n_samples=n_samples, n_features=2, centers=centers, random_state=42)    
    elif dataset_type == "moons":
        X, y_true = make_moons(n_samples=n_samples, noise=0.1, random_state=42)
    
    kmeans = KMeans(k=k)
    labels = kmeans.fit(X)

    ari_text = ""
    if dataset_type in ["blobs", "moons"]:
        ari = adjusted_rand_score(y_true, labels)
        ari_text = f"Adjusted Rand Index (vs ground truth): {ari:.3f}"

    fig = blank_figure()    
    
    fig.add_trace(go.Scatter(
        x=X[:, 0], y=X[:, 1],
        mode="markers",
        marker=dict(color=labels, colorscale="Viridis", size=8, line=dict(width=1, color="black")),
        name="Data points"
    ))

    # Centroids
    fig.add_trace(go.Scatter(
        x=kmeans.centroids[:, 0], y=kmeans.centroids[:, 1],
        mode="markers",
        marker=dict(symbol="star", size=15, color=list(range(len(kmeans.centroids))),
                    colorscale="Viridis", line=dict(width=2, color="black")),
        name="Centroids"
    ))

    fig.update_layout(
        title=f"KMeans Results (k={k}, samples={n_samples})",
        xaxis_title="Feature 1",
        yaxis_title="Feature 2"
    )

    return fig, ari_text    


@dash.callback(
    Output("kmeans-original-image", "figure"),
    Output("kmeans-compressed-image", "figure"),
    Output("img-size-text", "children"),
    Input("kmeans-image-btn", "n_clicks"),
    State("kmeans-image-k", "value"),
    prevent_initial_call=True
)
def compress_image(n_clicks, k):
    # Load China Image
    flower = load_sample_image("flower.jpg")   # shape (427, 640, 3)
    
    img = np.array(flower, dtype=np.float64)
    
    img_small = resize(flower, (128, 128), anti_aliasing=True, preserve_range=True)
    
    img = np.array(img_small, dtype=np.float64) / 255.0    

    h, w, c = img.shape
    X = img.reshape(-1, 3)   # (H*W, 3)

    kmeans = KMeans(k=k)
    labels = kmeans.fit(X)

    compressed_img = kmeans.centroids[labels].reshape(h, w, 3)

    compressed_img = np.clip(compressed_img * 255, 0, 255).astype("uint8")
    
    buffer = io.BytesIO()
    compressed_img = compressed_img.astype("uint8")  # <- cast to supported dtype    
    Image.fromarray(compressed_img).save(buffer, format="PNG")
    img_compressed_size_kb = len(buffer.getvalue()) / 1024
    img_compressed_txt = f"Compressed Image Size: {float(img_compressed_size_kb):.2f} KB"    

    original_img = (img * 255).astype("uint8")    
    original_img = original_img.astype("uint8")  # <- cast to supported dtype    

    buffer = io.BytesIO()
    Image.fromarray(original_img).save(buffer, format="PNG")
    img_original_size_kb = len(buffer.getvalue()) / 1024
    img_original_txt = f"Original Image Size: {float(img_original_size_kb):.2f} KB"     

    fig_original = go.Figure(go.Image(z=original_img))
    fig_original.update_layout(title="Original Image")

    # 5. Plot compressed image
    fig_compressed = go.Figure(go.Image(z=compressed_img))
    fig_compressed.update_layout(title=f"Compressed Image with {k} colors")


    size_text = [
        html.H4(img_original_txt),
        html.H4(img_compressed_txt),
    ]

    return fig_original, fig_compressed, size_text