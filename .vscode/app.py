from flask import Flask, render_template, request
from config import UPLOAD_FOLDER
from ai.predict import predict_skin_disease
from utils.image_utils import save_image
import os

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        image = request.files["image"]
        age = request.form.get("age")
        symptom = request.form.get("symptom")

        image_path = save_image(image, app.config["UPLOAD_FOLDER"])
        predictions = predict_skin_disease(image_path)

        return render_template(
            "result.html",
            predictions=predictions,
            age=age,
            symptom=symptom
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
