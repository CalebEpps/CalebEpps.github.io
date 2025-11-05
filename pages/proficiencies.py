import dash
from dash import html, dcc

dash.register_page(
    __name__,
    path="/skills",
    name="Proficiencies"
)

layout = html.Div([    

    # Hero Section
    html.Div([
        html.H1("Proficiencies"),
        html.P("Languages, tools, and technical expertise.")
    ], className="hero"),

    # Proficiencies Section
    html.Div([
        html.H2("Technical Skills", className="section-title"),

        html.Div([
            html.Div([
                html.H3("Languages / Frameworks", className="skill-title"),
                html.Ul([
                    html.Li("Java"), html.Li("Python"), html.Li("JavaScript"),
                    html.Li("C#"), html.Li("C++"), html.Li("React"),
                    html.Li("SQL"), html.Li("Dash"), html.Li("Flask"),
                ])
            ], className="skill-card"),

            html.Div([
                html.H3("Tools / Editors", className="skill-title"),
                html.Ul([
                    html.Li("VSCode"), html.Li("Vi/Vim"), html.Li("Docker"),
                    html.Li("Jupyter Notebooks"), html.Li("Spyder"),
                    html.Li("Visual Studio"),
                ])
            ], className="skill-card"),

            html.Div([
                html.H3("Proficiencies", className="skill-title"),
                html.Ul([
                    html.Li("Artificial Intelligence"),
                    html.Li("Linux & Windows Development"),
                    html.Li("GitHub"),
                    html.Li("Computer Vision"),
                    html.Li("Mathematics"),
                    html.Li("PyTorch"), html.Li("TensorFlow"), html.Li("Keras"),
                    html.Li("Azure"),
                    html.Li("Rocketry"),
                    html.Li("Missile Ballistics"),
                    html.Li("Data Science"),
                    html.Li("Data Wrangling"),
                    html.Li("Pandas, Numpy, Cupy, Dask, Sci-kit Learn,  and other Various Python Data Libraries"),

                ])
            ], className="skill-card"),

        ], className="skill-grid"),

    ], className="section")

])