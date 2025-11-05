import dash
from dash import html, dcc
import os



dash.register_page(
    __name__,
    path="/",
    name="home"
)

layout = html.Div([

    # Hero
html.Div([
    html.H1("Caleb Epps - AI Developer"),
    html.P("Machine Learning • Artificial Intelligence • Data Science", className="hero-subtitle"),
    html.P("Email: caleb.a.epps@gmail.com", className="hero-contact"),
    html.P("Github: https://github.com/CalebEpps", className="hero-contact"),
], id="overlay", className="hero"),

    html.Section([
        html.H2("Personal", className="section-title"),
        html.Div([

            dcc.Link(
                html.Div([
                    html.Img(src="/assets/employment-img.png"),
                    html.H3("Employment")
                ], className="card"),
                href="/employment"
            ),   

            dcc.Link(
                html.Div([
                    html.Img(src="/assets/education-img.png"),
                    html.H3("Education")
                ], className="card"),
                href="/education"
            ),                      

        ], className="card-grid"),
    ], className="section"),    

    # Projects Section, for personal projects
    html.Section([
        html.H2("Portfolio", className="section-title"),
        html.Div([
            
            dcc.Link(
                html.Div([
                    html.Img(src="/assets/projects-img.png"),
                    html.H3("Projects")
                ], className="card"),
                href="/projects"
            ),

            # add more project cards here
        ], className="card-grid")
    ], className="section"),

    # Algorithms Section, for sandbox simulations
    html.Section([
        html.H2("Algorithm Implementations", className="section-title"),
        html.Div([

            dcc.Link(
                html.Div([
                    html.Img(src="/assets/pca-img.jpg"),
                    html.H3("PCA")
                ], className="card"),
                href="/pca"
            ),

            dcc.Link(
                html.Div([
                    html.Img(src="/assets/kmeans-img.jpg"),
                    html.H3("KMeans")
                ], className="card"),
                href="/kmeans"
            ),

            dcc.Link(
                html.Div([
                    html.Img(src="/assets/bayes-img.jpg"),
                    html.H3("Bayes Classifier")
                ], className="card"),
                href="/bayes"
            ),

            dcc.Link(
                html.Div([
                    html.Img(src="/assets/decisiontree-img.jpg"),
                    html.H3("Decision Tree")
                ], className="card"),
                href="/decisiontree"
            ),

            dcc.Link(
                html.Div([
                    html.Img(src="/assets/fpdetect-img.png"),
                    html.H3("Fingerprint Detection")
                ], className="card"),
                href="/fpdetect"
            ),                               

        ], className="card-grid")
    ], className="section")

])