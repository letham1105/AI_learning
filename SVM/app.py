from flask import Flask, request, jsonify, send_from_directory
from sklearn import svm
import numpy as np
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route("/")
def serve_index():
    return send_from_directory(os.path.dirname(__file__), "index.html")

@app.route("/train", methods=["POST"])
def train_svm():
    data = request.json
    points = np.array(data["points"])
    labels = np.array(data["labels"])

    kernel = data.get("kernel", "linear")
    C = float(data.get("C", 1.0))
    gamma = data.get("gamma", "scale")
    degree = int(data.get("degree", 3))
    coef0 = float(data.get("coef0", 0.0))

    clf = svm.SVC(kernel=kernel, C=C, gamma=gamma, degree=degree, coef0=coef0)
    clf.fit(points, labels)

    x_min, x_max = points[:, 0].min() - 10, points[:, 0].max() + 10
    y_min, y_max = points[:, 1].min() - 10, points[:, 1].max() + 10
    xx, yy = np.meshgrid(np.linspace(x_min, x_max, 200),
                         np.linspace(y_min, y_max, 200))

    Z = clf.decision_function(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)

    return jsonify({
        "xx": xx.tolist(),
        "yy": yy.tolist(),
        "zz": Z.tolist(),
        "support_vectors": clf.support_vectors_.tolist(),
        "x_min": x_min, "x_max": x_max,
        "y_min": y_min, "y_max": y_max
    })

if __name__ == "__main__":
    app.run(debug=True)
