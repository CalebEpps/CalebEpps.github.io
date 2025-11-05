#!/home/keyofsing/Projects/AI/venv/bin/python


import dash
from dash import Dash, html, dcc

from src.register_theme import register_theme


register_theme()


app = Dash(__name__, use_pages=True)

server = app.server

app.layout = html.Div(
    [
# Navbar
    html.Div([
        html.A("Home", href="/", className="nav-link"),
        html.A("Projects", href="/projects", className="nav-link"),
        html.A("Employment", href="/employment", className="nav-link"),
        html.A("Education", href="/education", className="nav-link"),
        html.A("Proficiencies", href="/skills", className="nav-link"),
    ], className="navbar"),

        dash.page_container

    ]
)

app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>ML Playground</title>
        {%favicon%}
        {%css%}
        <style>
            .nav-link {
                color: #ecf0f1;
                text-decoration: none;
                font-weight: 500;
                font-size: 16px;
                transition: color 0.2s ease;
            }
            .nav-link:hover {
                color: #1abc9c;
                text-decoration: underline;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''


if __name__ == "__main__":
    app.run(debug=False, use_reloader=False, port=8051, host='0.0.0.0')