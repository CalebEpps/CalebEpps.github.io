import dash
from dash import html, dcc, Input, Output, State
import plotly.graph_objects as go
import numpy as np
from sklearn.datasets import make_blobs, make_moons, make_circles
from src.NaiveBayes import NaiveBayes



dash.register_page(
    __name__,
    path="/employment",
    name="Employment History"
)

layout = html.Div([

    # Hero Section
    html.Div([
        html.H1("Employment History"),
    ], className="hero"),

    # Employment Section
    html.Div([
        html.H2("Professional Experience", className="section-title"),

        # Job Entries
        html.Div([
            html.Div([
                html.H3("AI Developer", className="job-title"),
                html.P("1st Edge – Redstone Arsenal – MDA • Huntsville, AL", className="job-subtitle"),
                html.P("01/2024 – 08/2025", className="job-dates"),
                html.Ul([
                    html.Li("Reduced database storage by 65% using classification models to determine row validity."),
                    html.Li("Optimized datasets (250,000+ entries) using clustering algorithms with minimal runtime."),
                    html.Li("Developed MLP, GRU, and TCN models with custom loss functions for trajectory generation."),
                    html.Li("Integrated kinematic models into air-gapped workflows with minimal external libraries."),
                    html.Li("Created a Cesium-powered frontend for simulation and visualization of model outputs."),
                ])
            ], className="job-card"),

            html.Div([
                html.H3("Software Engineering Intern", className="job-title"),
                html.P("Warner Robins Air Force Base • Warner Robins, GA", className="job-subtitle"),
                html.P("06/2023 – 08/2023", className="job-dates"),
                html.Ul([
                    html.Li("Assisted in developing a portable offline translation device using neural networks."),
                    html.Li("Followed Agile principles with Jira for sprint planning and feature design."),
                    html.Li("Contributed to AI integration and development (ISR) with the 402th SWEG team."),
                ])
            ], className="job-card"),

            html.Div([
                html.H3("IT Support Specialist", className="job-title"),
                html.P("Valdosta State University • Valdosta, GA", className="job-subtitle"),
                html.P("12/2014 – 10/2016 | 10/2021 – 12/2023", className="job-dates"),
                html.Ul([
                    html.Li("Managed and resolved hardware/software issues using a ticketing system."),
                    html.Li("Trained new hires and faculty on technology systems."),
                    html.Li("Administered Active Directory and group policies."),
                    html.Li("Performed in-field diagnostics for hardware and software troubleshooting."),
                ])
            ], className="job-card"),

            html.Div([
                html.H3("Computer Science Tutor", className="job-title"),
                html.P("Valdosta State University • Valdosta, GA", className="job-subtitle"),
                html.P("01/01/2023 – 05/21/2023", className="job-dates"),
                html.Ul([
                    html.Li("Assisted students of all years in mathematics and computer science studies"),
                    html.Li("Spent time teambuilding and learning how to function in a team."),
                    html.Li("Handled own scheduling and contacting students to set times."),
                ])
            ], className="job-card"),            

            html.Div([
                html.H3("Business Services Freelancer", className="job-title"),
                html.P("Self-Employed • Remote", className="job-subtitle"),
                html.P("10/2016 – 12/2020", className="job-dates"),
                html.Ul([
                    html.Li("Consulted clients on business plans to maximize revenue potential."),
                    html.Li("Performed web administration to ensure maximum uptime."),
                    html.Li("Developed SEO and keyword strategies for increased engagement."),
                ])
            ], className="job-card"),
        ], className="timeline"),

    ], className="section")

])