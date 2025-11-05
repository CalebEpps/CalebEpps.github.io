import dash
from dash import html, dcc

dash.register_page(
    __name__,
    path="/education",
    name="Education"
)

layout = html.Div([

    # Hero Section
    html.Div([
        html.H1("Education & Certifications"),
        html.P("Academic achievements and professional qualifications.")
    ], className="hero"),

    # Education Section
    html.Div([
        html.H2("Education", className="section-title"),
        html.Div([
            html.Div([
                html.H3("B.S. in Computer Science", className="edu-title"),
                html.P("Valdosta State University • Valdosta, GA", className="edu-subtitle"),
                html.P("December 2023", className="edu-dates"),
            ], className="edu-card"),
        ], className="edu-grid"),
    ], className="section"),

    # Certifications Section
    html.Div([
        html.H2("Certifications", className="section-title"),
        html.Div([
            html.Div([
                html.Ul([
                    html.Li("Active Secret Clearance"),
                    html.Li("TGx Software Training"),
                ])
            ], className="cert-card"),
        ], className="cert-grid"),
    ], className="section")

])