from flask import Flask, render_template, request

app = Flask(__name__)

# Disease → approx cost for demo
disease_data = {
    "fever": 300,
    "heart": 1500,
    "eye": 800,
    "bone": 1200
}

@app.route("/", methods=["GET", "POST"])
def home():
    disease = request.form.get("disease")
    # User location (browser)
    user_lat = request.form.get("lat")
    user_lon = request.form.get("lon")

    # calculate cheapest hospital based on disease
    cheapest = None
    if disease:
        cheapest = disease_data.get(disease.lower())

    return render_template("index.html",
                           disease=disease,
                           cheapest=cheapest,
                           user_lat=user_lat,
                           user_lon=user_lon)

if __name__ == "__main__":
    app.run(debug=True)
