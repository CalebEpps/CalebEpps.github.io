import dash
from dash import dcc, html, Input, Output, State
import dash_cytoscape as cyto
import plotly.express as px
import numpy as np
import pandas as pd

from sklearn.datasets import load_iris, load_wine, load_breast_cancer, load_digits
import seaborn as sns



from sklearn.datasets import load_iris


from src.DecisionTree import DecisionTree

data = load_iris()
X, y = data.data, data.target
feat_names = data.feature_names
target_names = data.target_names

tree = DecisionTree(max_depth=3)
tree.fit(X, y)

# Helper function for building the cytoscape format (New thing for me, let's go!)
def create_cytoscape_pieces(node, parent=None, depth=0, idx=0, edge_label=None):
    elements = []
    node_id = f"{depth}-{idx}"

    # Node label: just question or leaf class
    if node.is_leaf_node():
        label = f"Leaf: {target_names[node.value]}"
    else:
        feature_name = feat_names[node.feature]
        label = f"Is {feature_name} ≤ {round(node.threshold, 2)}?"

    # Add node
    elements.append({
        "data": {"id": node_id, "label": label},
    })

    # Add edge with label if not root
    if parent is not None:
        elements.append({
            "data": {"source": parent, "target": node_id, "label": edge_label}
        })

    # Recurse if not leaf
    if not node.is_leaf_node():
        # Left child = condition true
        elements += create_cytoscape_pieces(node.left, node_id, depth+1, idx*2, "YES (≤)")
        # Right child = condition false
        elements += create_cytoscape_pieces(node.right, node_id, depth+1, idx*2+1, "NO (>)")

    return elements

def load_dataset(name):
    if name == "iris":
        data = load_iris()
        return data.data, data.target, data.feature_names, data.target_names

    elif name == "wine":
        data = load_wine()
        return data.data, data.target, data.feature_names, data.target_names

    elif name == "breast_cancer":
        data = load_breast_cancer()
        return data.data, data.target, data.feature_names, data.target_names

    elif name == "digits":
        data = load_digits()
        feat_names = [f"pixel_{i}" for i in range(data.data.shape[1])]
        return data.data, data.target, feat_names, data.target_names

    elif name == "penguins":
        penguins = sns.load_dataset("penguins").dropna()
        X = penguins[["bill_length_mm","bill_depth_mm","flipper_length_mm","body_mass_g"]].values
        y = penguins["species"].astype("category").cat.codes.values
        feat_names = ["bill_length_mm","bill_depth_mm","flipper_length_mm","body_mass_g"]
        target_names = penguins["species"].astype("category").cat.categories
        return X, y, feat_names, target_names

elements = create_cytoscape_pieces(tree.root)
cytoscape_stylesheet = [
    # Style for nodes
    {
        "selector": "node",
        "style": {
            "content": "data(label)",   # Show node's label
            "text-valign": "center",
            "color": "white",
            "background-color": "#9b59b6",
            "text-outline-width": 1,
            "text-outline-color": "#333",
            "font-size": "12px"
        }
    },
    # Style for edges
    {
        "selector": "edge",
        "style": {
            "curve-style": "bezier",
            "target-arrow-shape": "triangle",
            "label": "data(label)",     # Show YES / NO
            "font-size": "10px",
            "text-background-color": "#222",
            "text-background-opacity": 0.8,
            "text-background-shape": "roundrectangle",
            "text-rotation": "autorotate",
            "color": "white",
            "line-color": "#aaa",
            "target-arrow-color": "#aaa"
        }
    }
]



# Start of Dash
dash.register_page(
    __name__,
    path="/decisiontree",
    name="Decision Trees"
)

layout = html.Div([
    html.H1("Decision Tree Demonstration with Iris Dataset"),    

    html.Div([

        html.H3("Options"),

        html.Label("Select Dataset", className="control-label"),
        dcc.Dropdown(
            id="dataset-choice",
            options=[
                {"label": "Iris", "value": "iris"},
                {"label": "Wine", "value": "wine"},
                {"label": "Breast Cancer", "value": "breast_cancer"},
                {"label": "Digits", "value": "digits"},
                {"label": "Penguins", "value": "penguins"},
            ],
            value="iris",   # default
            clearable=False,
            style={"marginBottom": "1rem"}
        ),


        html.Label("Max Depth", className="control-label"),
        dcc.Slider(
                id=f"max-depth",
                min=1,
                max=5,
                step=1,
                value=3,
                tooltip={"placement": "bottom"}
        ),
        

        html.Label("Number of Features", className="control-label"),
        dcc.Slider(
                id=f"num-feats",
                min=1,
                max=X.shape[1],
                step=1,
                value=3,
                tooltip={"placement": "bottom"}
        ),        

        
        html.Button(
            "Make Tree",
            id="run-tree",
            n_clicks=0,
        ),


    ]),

    html.Div(
        id="feat-sliders",
        children=[
        html.H3("Input Features"),

        *[html.Div([
            html.Label(feat_names[i], className="control-label"),
            dcc.Slider(
                id=f"feature-{i}",
                min=float(X[:, i].min()),
                max=float(X[:, i].max()),
                step=0.1,
                value=float(X[:, i].mean()),
                marks={float(round(v,1)): str(round(v,1)) for v in np.linspace(X[:, i].min(), X[:, i].max(), 5)},
                tooltip={"placement": "bottom"}
            )
        ], style={"marginBottom": "2rem"}) for i in range(X.shape[1])]
    ], style={"width": "40%", "float": "left", "padding": "1rem"}),


    html.Div([

        html.H3("Tree Visualization"),
        

        cyto.Cytoscape(
            id="tree-cytoscape",
            elements=elements,
            layout={
                "name": "breadthfirst",
                "directed": True,
                "roots": "[id = '0-0']",   # root node id
                "spacingFactor": 1.5
            },
            style={"width": "100%", "height": "500px"},
            stylesheet=cytoscape_stylesheet
            ),
        html.Div(id="prediction-output", style={"marginTop": "20px"}),
        dcc.Markdown(id="rule-chain", style={"background": "#f9f9f9", "padding": "10px"})
    ], style={"width": "55%", "float": "right" }),

    html.Div([
        dcc.Markdown(
            """
# Decision Trees

Decision trees are **supervised machine learning models** that split data into branches
based on simple **yes/no questions** about the input features.  
Each branch represents a decision rule, and each leaf node gives a prediction.
Decision trees classify data by repeatedly asking **threshold-based questions**.  
They balance simplicity (rules easy to read) with accuracy, and they form the foundation
for more advanced models like **Random Forests** and **Gradient Boosted Trees**.
"""
        , style={"marginTop": "3rem", "padding": "2rem", "background": "rgba(30,25,40,0.85)", "borderRadius": "10px"})
    ])
])    


@dash.callback(
    Output("tree-cytoscape", "elements"),
    Output("feat-sliders", "children"),
    Input("run-tree", "n_clicks"),
    State("dataset-choice", "value"),    
    State("max-depth", "value"),
    State("num-feats", "value"),
    prevent_initial_call=True
)
def update_tree(n_clicks, dataset_name, max_depth, num_feats):  
    X, y, feat_names, target_names = load_dataset(dataset_name)    
    tree = DecisionTree(max_depth=max_depth, n_features=min(num_feats, X.shape[1]))
    tree.fit(X, y)    
    elements = create_cytoscape_pieces(tree.root)

    children = []
    children.append(html.H3("Input Features"))

    sliders = [html.Div([
            html.Label(feat_names[i], className="control-label"),
            dcc.Slider(
                id=f"feature-{i}",
                min=float(X[:, i].min()),
                max=float(X[:, i].max()),
                step=0.1,
                value=float(X[:, i].mean()),
                marks={float(round(v,1)): str(round(v,1)) for v in np.linspace(X[:, i].min(), X[:, i].max(), 5)},
                tooltip={"placement": "bottom"}
            )
        ], style={"marginBottom": "2rem"}) for i in range(X.shape[1])]
    
    children.extend(sliders)


    return elements, children


@dash.callback(
    [Output("prediction-output", "children"),
     Output("rule-chain", "children")],
     [Input(f"feature-{i}", "value") for i in range(X.shape[1])] # You can use lists here!
)
def update_pred(*values): # values. Feature Slider inputs. :)
    sample = np.array(values).reshape(1, -1)
    pred = tree.predict(sample)[0]
    label = target_names[pred]

    path_rules = []
    node = tree.root
    while not node.is_leaf_node():
        feature = feat_names[node.feature]
        thr = node.threshold
        if sample[0, node.feature] <= thr:
            path_rules.append(f"- If **{feature} ≤ {thr:.2f}**, go LEFT")
            node = node.left
        else:
            path_rules.append(f"- If **{feature} > {thr:.2f}**, go RIGHT")
            node = node.right

    path_rules.append(f"-> Predict **{target_names[node.value]}**")

    return f"Prediction: {label}", "\n".join(path_rules)



