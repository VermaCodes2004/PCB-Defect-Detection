from flask import Flask, render_template, request, jsonify
import os
from main import run_pipeline

app = Flask(__name__)

UPLOAD_FOLDER = "static"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/upload', methods=['POST'])
def upload():

    file = request.files['image']

    if file.filename == '':
        return jsonify({"error": "No file selected"})

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    result = run_pipeline(filepath)

    if not result:
        return jsonify({"error": "Template not found"})

    return jsonify({
        "defects": result["defects"],
        "decision": result["final_decision"],
        "severity":result["overall_severity"],
        "image": result["image_path"]
    })


if __name__ == "__main__":
    app.run(debug=True)