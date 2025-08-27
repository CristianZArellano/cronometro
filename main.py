import time

import flask
from flask import jsonify, render_template

app = flask.Flask(__name__)

# Estado del cronómetro
cronometro = {"start_time": None, "elapsed": 0, "running": False}


@app.route("/")
def index():
    return render_template("cronometro.html")


@app.route("/start", methods=["POST"])
def start():
    cronometro["start_time"] = time.time()
    cronometro["elapsed"] = 0
    cronometro["running"] = True
    return jsonify({"message": "Cronómetro iniciado"})


@app.route("/pause", methods=["POST"])
def pause():
    if cronometro["running"]:
        cronometro["elapsed"] += time.time() - cronometro["start_time"]
        cronometro["running"] = False
    return jsonify({"message": "Cronómetro pausado"})


@app.route("/resume", methods=["POST"])
def resume():
    if not cronometro["running"]:
        cronometro["start_time"] = time.time()
        cronometro["running"] = True
    return jsonify({"message": "Cronómetro continuado"})


@app.route("/reset", methods=["POST"])
def reset():
    cronometro["start_time"] = None
    cronometro["elapsed"] = 0
    cronometro["running"] = False
    return jsonify({"message": "Cronómetro reiniciado"})


@app.route("/time", methods=["GET"])
def get_time():
    total = cronometro["elapsed"]
    if cronometro["running"]:
        total += time.time() - cronometro["start_time"]

    h = int(total // 3600)
    m = int((total % 3600) // 60)
    s = int(total % 60)
    return jsonify({"time": f"{h:02}:{m:02}:{s:02}", "running": cronometro["running"]})


if __name__ == "__main__":
    app.run(debug=True)
