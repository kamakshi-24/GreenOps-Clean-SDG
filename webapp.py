import os
import socket

from flask import Flask, render_template, request, url_for
from core.engine import analyze_process, compare_scenarios
import plotly.graph_objects as go
import plotly.io as pio

app = Flask(__name__)

defaults = dict(
    waste_tpd=50.0,
    plastic_quality=65,
    temperature=850,
    steam_ratio=0.8,
    oxygen_ratio=0.35,
    renewable_share=45,
)


def build_gauge(score):
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            title={"text": "GreenOps Intelligence Score"},
            gauge={"axis": {"range": [0, 100]}, "bar": {"thickness": 0.3}},
        )
    )
    fig.update_layout(margin=dict(l=0, r=0, t=30, b=0), height=320)
    return pio.to_html(fig, full_html=False, include_plotlyjs="cdn")


def build_funnel():
    stages = ["Plastic Feed", "Pre-processing", "Gasifier", "Gas Cleaning", "Syngas", "Electricity"]
    values = [100, 92, 82, 77, 72, 61]
    fig = go.Figure(go.Funnel(y=stages, x=values, textinfo="value+percent initial"))
    fig.update_layout(margin=dict(l=0, r=0, t=30, b=0), height=360)
    return pio.to_html(fig, full_html=False, include_plotlyjs="cdn")


def parse_float(value, fallback):
    try:
        return float(value)
    except (TypeError, ValueError):
        return fallback


def get_inputs(prefix=""):
    return dict(
        waste_tpd=parse_float(request.form.get(f"{prefix}waste_tpd"), defaults["waste_tpd"]),
        plastic_quality=parse_float(request.form.get(f"{prefix}plastic_quality"), defaults["plastic_quality"]),
        temperature=parse_float(request.form.get(f"{prefix}temperature"), defaults["temperature"]),
        steam_ratio=parse_float(request.form.get(f"{prefix}steam_ratio"), defaults["steam_ratio"]),
        oxygen_ratio=parse_float(request.form.get(f"{prefix}oxygen_ratio"), defaults["oxygen_ratio"]),
        renewable_share=parse_float(request.form.get(f"{prefix}renewable_share"), defaults["renewable_share"]),
    )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    result = analyze_process(**defaults)
    chart = build_gauge(result["score"])
    return render_template("executive_dashboard.html", result=result, chart=chart)


@app.route("/simulator", methods=["GET", "POST"])
def simulator():
    result = None
    form = defaults.copy()
    if request.method == "POST":
        form = get_inputs()
        result = analyze_process(**form)
    return render_template("simulator.html", form=form, result=result)


@app.route("/digital-twin")
def digital_twin():
    result = analyze_process(**defaults)
    chart = build_funnel()
    return render_template("digital_twin.html", result=result, chart=chart)


@app.route("/scenario-lab", methods=["GET", "POST"])
def scenario_lab():
    comparison = None
    form_a = defaults.copy()
    form_b = defaults.copy()
    if request.method == "POST":
        form_a = get_inputs("a_")
        form_b = get_inputs("b_")
        ra, rb, winner = compare_scenarios(form_a, form_b)
        comparison = {
            "scenario_a": ra,
            "scenario_b": rb,
            "winner": winner,
            "metrics": [
                ("GreenOps Score", ra["score"], rb["score"]),
                ("Syngas Index", ra["syngas_index"], rb["syngas_index"]),
                ("Energy Potential (MWh/day)", ra["energy_mwh_day"], rb["energy_mwh_day"]),
                ("Climate Index", ra["climate_index"], rb["climate_index"]),
            ],
        }
    return render_template("scenario_lab.html", form_a=form_a, form_b=form_b, comparison=comparison)


@app.route("/about")
def about():
    return render_template("about.html")


def find_free_port(start_port=5000, max_tries=20):
    for port in range(start_port, start_port + max_tries):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind(("0.0.0.0", port))
                return port
            except OSError:
                continue
    return None


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    if port == 5000:
        port = find_free_port(5000) or 5000
    app.run(debug=True, host="0.0.0.0", port=port)
