from flask import Flask, render_template, request
import pickle
import re

app = Flask(__name__)

# Load vectorizer and model
vector = pickle.load(open("vectorizer.pkl", "rb"))
model = pickle.load(open("phishing.pkl", "rb"))


# ---------------- HOME ----------------
@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        url = request.form["url"]

        # Remove http://, https:// and www.
        cleaned_url = re.sub(r"^https?://(www\.)?", "", url)

        # Prediction
        predict = model.predict(
            vector.transform([cleaned_url])
        )[0]

        if predict == "bad":
            predict = "This is a Phishing website !!"

        elif predict == "good":
            predict = "This is healthy and good website !!"

        else:
            predict = "Something went wrong !!"

        return render_template("index.html", predict=predict)

    return render_template("index.html")


# ---------------- DETECTION ----------------
@app.route("/detection", methods=["GET", "POST"])
def detection():

    prediction = None

    if request.method == "POST":

        url = request.form["url"]

        # Remove http://, https:// and www.
        cleaned_url = re.sub(r"^https?://(www\.)?", "", url)

        # Prediction using your existing model
        predict = model.predict(
            vector.transform([cleaned_url])
        )[0]

        if predict == "bad":
            prediction = "This is a Phishing website !!"

        elif predict == "good":
            prediction = "This is healthy and good website !!"

        else:
            prediction = "Something went wrong !!"

    return render_template(
        "detection.html",
        prediction=prediction
    )


# ---------------- ABOUT ----------------
@app.route("/about")
def about():
    return render_template("about.html")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)
