from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='static')

# Minimax / Alpha-Beta recursive functions
def minimax(node, depth, maximizing):
    if "value" in node or depth == 0:
        return node.get("value", 0)  # fallback về 0 nếu chưa có giá trị

    if maximizing:
        max_eval = float('-inf')
        for child in node["children"]:
            val = minimax(child, depth - 1, False)
            max_eval = max(max_eval, val)
        node["value"] = max_eval
        return max_eval
    else:
        min_eval = float('inf')
        for child in node["children"]:
            val = minimax(child, depth - 1, True)
            min_eval = min(min_eval, val)
        node["value"] = min_eval
        return min_eval

def alphabeta(node, depth, alpha, beta, maximizing):
    if "value" in node or depth == 0:
        return node.get("value", 0)  # fallback nếu không có value

    if maximizing:
        value = float('-inf')
        for child in node["children"]:
            val = alphabeta(child, depth - 1, alpha, beta, False)
            value = max(value, val)
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        node["value"] = value
        return value
    else:
        value = float('inf')
        for child in node["children"]:
            val = alphabeta(child, depth - 1, alpha, beta, True)
            value = min(value, val)
            beta = min(beta, value)
            if alpha >= beta:
                break
        node["value"] = value
        return value


@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

if __name__ == '__main__':
    app.run(debug=True)
