from flask import Flask, render_template, request, jsonify
import numpy as np

app = Flask(__name__)

# Hàm chi phí (ví dụ paraboloid): f(h1,h2) = h1^2 + h2^2
def cost(h1, h2):
    return h1**2 + h2**2

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/gradient_descent", methods=["POST"])
def gradient_descent():
    data = request.json
    lr = float(data.get("lr", 0.1))
    steps = int(data.get("steps", 20))

    h1, h2 = 4.0, 3.0   # điểm khởi tạo
    history = []

    for _ in range(steps):
        z = cost(h1, h2)
        history.append({"h1": h1, "h2": h2, "z": z})

        # Gradient: df/dh1 = 2*h1, df/dh2 = 2*h2
        grad_h1, grad_h2 = 2*h1, 2*h2

        # update
        h1 -= lr * grad_h1
        h2 -= lr * grad_h2

    return jsonify(history)

if __name__ == "__main__":
    app.run(debug=True)
