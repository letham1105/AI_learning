from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template_string(open("index.html").read())

@app.route("/gradient_descent", methods=["POST"])
def gradient_descent():
    data = request.json
    lr = data.get("lr", 0.2)
    steps = data.get("steps", 20)

    # Gradient Descent cho f(x) = 0.5 * x^2
    x = 4.0
    history = []
    for _ in range(steps):
        y = 0.5 * x * x
        history.append({"x": x, "y": y})
        x = x - lr * x   # vì f'(x) = x

    return jsonify(history)

if __name__ == "__main__":
    app.run(debug=True)
