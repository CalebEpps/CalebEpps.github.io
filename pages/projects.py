import dash
from dash import html, dcc

dash.register_page(
    __name__,
    path="/projects",
    name="Projects"
)

layout = html.Div([        

    html.Div([
        html.H1("Projects"),
        html.P("Project History (Professional and Personal)"),

    ], className="hero"),

    html.Div([
        html.H2("Personal Project Highlights", className="section-title"),

        html.Div([
            html.Div([
                html.H3("CS490 Senior Seminar"),
                html.P("Built a Pytorch Convolutional Neural Network to classify articles of clothing."),
                html.A("View Repository", href="https://github.com/CalebEpps/CS490-SeniorSem", target="_blank")
            ], className="project-card"),

            html.Div([
                html.H3("End-To-End Delay Calculator"),
                html.P("Python tool for network analysis — includes algorithmic efficiency and performance profiling."),
                html.A("View Repository", href="https://github.com/CalebEpps/EndToEndDelayCalculator", target="_blank")
            ], className="project-card"),

            html.Div([
                html.H3("Music Prediction Analysis"),
                html.P("A research project that explored the Billboard top 100's song traits to determine predictable trends through 2050."),
            ], className="project-card"),            

            html.Div([
                html.H3("DNDestiny Loot Generator"),
                html.P("Python QT Application that generates random loot items for use by a dungeon master in DNDestiny."),
                html.A("View Repository", href="https://github.com/CalebEpps/DNDestiny-Loot-Generator", target="_blank")
            ], className="project-card"),

        ], className="project-grid"),

    ], className="section"),

    html.Div([
        html.H2("Professionally Delivered Products", className="section-title"),

        html.Div([
            html.Div([
                html.H3("Topological Index Classification Model"),
                html.P("Trained a classification model based on geographical research classifying landmarks by their topological index."),
            ], className="project-card"),

            html.Div([
                html.H3("Kinematic Generation Model"),
                html.P("Developed and deployed a series of GRU, TCN, and MLP models implemented in Tensorflow to generate 6 DoF kinematics."),
            ], className="project-card"),

            html.Div([
                html.H3("Clustering Data Analysis Frontend"),
                html.P("Developed and deployed a dash application that used K-Means and K-Medoids clustering to cluster and identify optimal centroids in datasets of 180+ features."),
            ], className="project-card"),            

            html.Div([
                html.H3("Sampler Tool"),
                html.P("Tool using a self-hosted Maptiler server to serve and retrieve vector tiles and sample areas based on classes present."),
            ], className="project-card"),

        ], className="project-grid"),

    ], className="section")    

])