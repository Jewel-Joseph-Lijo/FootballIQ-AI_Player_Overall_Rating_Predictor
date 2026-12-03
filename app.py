from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load Models
outfield_model = joblib.load("models/outfield_model.pkl")
gk_model = joblib.load("models/gk_model.pkl")

# Outfield model features
outfield_features = [
    "Age",
    "Height",
    "Weight",
    "PaceTotal",
    "ShootingTotal",
    "PassingTotal",
    "DribblingTotal",
    "DefendingTotal",
    "PhysicalityTotal",
    "BestPosition_CB",
    "BestPosition_CDM",
    "BestPosition_CAM",
    "BestPosition_CM",
    "BestPosition_CF",
    "BestPosition_LB",
    "BestPosition_LM",
    "BestPosition_LW",
    "BestPosition_LWB",
    "BestPosition_RB",
    "BestPosition_RM",
    "BestPosition_RW",
    "BestPosition_RWB",
    "BestPosition_ST"
]

# Goalkeeper model features
gk_features = [
    "Age",
    "Height",
    "Weight",
    "GKDiving",
    "GKHandling",
    "GKKicking",
    "GKPositioning",
    "GKReflexes"
]


@app.route("/", methods=["GET", "POST"])
def prediction():

    defaults = {
        "age": 24,
        "height": 180,
        "weight": 75,
        "position": "ST",
        "pace": 78,
        "shooting": 76,
        "passing": 74,
        "dribbling": 79,
        "defending": 52,
        "physicality": 73,
        "diving": 78,
        "handling": 75,
        "kicking": 72,
        "reflexes": 81,
        "gkpositioning": 77,
    }

    prediction = None
    form_values = defaults.copy()

    if request.method == "POST":
        position = request.form.get("position", defaults["position"])
        form_values["position"] = position
        form_values["age"] = request.form.get("age", defaults["age"])
        form_values["height"] = request.form.get("height", defaults["height"])
        form_values["weight"] = request.form.get("weight", defaults["weight"])

        if position == "GK":
            form_values["diving"] = request.form.get("diving", defaults["diving"])
            form_values["handling"] = request.form.get("handling", defaults["handling"])
            form_values["kicking"] = request.form.get("kicking", defaults["kicking"])
            form_values["gkpositioning"] = request.form.get("gkpositioning", defaults["gkpositioning"])
            form_values["reflexes"] = request.form.get("reflexes", defaults["reflexes"])

            input_data = pd.DataFrame([[
                float(form_values["age"]),
                float(form_values["height"]),
                float(form_values["weight"]),
                float(form_values["diving"]),
                float(form_values["handling"]),
                float(form_values["kicking"]),
                float(form_values["gkpositioning"]),
                float(form_values["reflexes"]),
            ]], columns=gk_features)

            prediction = round(gk_model.predict(input_data)[0])

        else:
            form_values["pace"] = request.form.get("pace", defaults["pace"])
            form_values["shooting"] = request.form.get("shooting", defaults["shooting"])
            form_values["passing"] = request.form.get("passing", defaults["passing"])
            form_values["dribbling"] = request.form.get("dribbling", defaults["dribbling"])
            form_values["defending"] = request.form.get("defending", defaults["defending"])
            form_values["physicality"] = request.form.get("physicality", defaults["physicality"])

            input_data = pd.DataFrame([[
                float(form_values["age"]),
                float(form_values["height"]),
                float(form_values["weight"]),
                float(form_values["pace"]),
                float(form_values["shooting"]),
                float(form_values["passing"]),
                float(form_values["dribbling"]),
                float(form_values["defending"]),
                float(form_values["physicality"]),
                0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
            ]], columns=outfield_features)

            # Set the selected position to 1
            position_column = "BestPosition_" + position

            if position_column not in outfield_features:
                raise ValueError("Invalid outfield position selected.")

            input_data[position_column] = 1

            prediction = round(outfield_model.predict(input_data)[0])

    return render_template(
        "prediction.html",
        prediction=prediction,
        **form_values
    )


if __name__ == "__main__":
    app.run(debug=False)