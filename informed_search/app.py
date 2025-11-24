# from flask import Flask, jsonify, request, send_from_directory
# import heapq

# app = Flask(__name__)

# # Đồ thị: graph[node] = [(neighbor, cost)]
# graph = {
#     'A': [('B', 1), ('C', 4), ('E', 10)],
#     'B': [('C', 2), ('D', 5), ('F', 7)],
#     'C': [('D', 1)],
#     'D': [('G', 3)],
#     'E': [('B', 3), ('G', 1)],
#     'F': [('G', 2)],
#     'G': []
# }


# # Heuristic cho từng node
# heuristic = {
#     'A': 7,
#     'B': 6,
#     'C': 2,
#     'D': 1,
#     'E': 5,
#     'F': 3,
#     'G': 0
# }

# # UCS - Uniform Cost Search (Giống Dijkstra)
# def ucs(start, goal):
#     queue = [(0, start, [])]  # (g, node, path)
#     best_g = {}  # Lưu chi phí nhỏ nhất từng node
#     steps = []

#     while queue:
#         g, node, path = heapq.heappop(queue)
#         steps.append({'node': node, 'cost': g, 'path': path + [node]})

#         if node == goal:
#             break

#         # Nếu từng đi node này với cost thấp hơn → bỏ qua
#         if node in best_g and g > best_g[node]:
#             continue

#         best_g[node] = g

#         for neighbor, weight in graph.get(node, []):
#             new_g = g + weight
#             heapq.heappush(queue, (new_g, neighbor, path + [node]))

#     return steps

# # Greedy Best-First Search
# def greedy(start, goal):
#     queue = [(heuristic[start], start, [])]  # (h, node, path)
#     visited = set()
#     steps = []

#     while queue:
#         h, node, path = heapq.heappop(queue)
#         steps.append({'node': node, 'h': h, 'path': path + [node]})

#         if node == goal:
#             break

#         if node in visited:
#             continue
#         visited.add(node)

#         for neighbor, weight in graph.get(node, []):
#             if neighbor not in visited:
#                 heapq.heappush(queue, (heuristic[neighbor], neighbor, path + [node]))

#     return steps

# # A* Search
# def astar(start, goal):
#     queue = [(heuristic[start], 0, start, [])]  # (f, g, node, path)
#     best_g = {}  # Lưu g(n) tốt nhất cho từng node
#     steps = []

#     while queue:
#         f, g, node, path = heapq.heappop(queue)
#         steps.append({'node': node, 'f': f, 'g': g, 'path': path + [node]})

#         if node == goal:
#             break

#         if node in best_g and g > best_g[node]:
#             continue

#         best_g[node] = g

#         for neighbor, weight in graph.get(node, []):
#             new_g = g + weight
#             new_f = new_g + heuristic[neighbor]
#             heapq.heappush(queue, (new_f, new_g, neighbor, path + [node]))

#     return steps

# @app.route('/')
# def serve_index():
#     return send_from_directory('static', 'index.html')

# @app.route('/api/search')
# def api_search():
#     algo = request.args.get('algo', 'ucs')
#     start = request.args.get('start', 'A')
#     goal = request.args.get('goal', 'G')

#     if algo == 'ucs':
#         result = ucs(start, goal)
#     elif algo == 'greedy':
#         result = greedy(start, goal)
#     elif algo == 'astar':
#         result = astar(start, goal)
#     else:
#         result = []

#     return jsonify(result)

# if __name__ == '__main__':
#     app.run(debug=True)
# === app.py (Flask backend) ===
from flask import Flask, jsonify, request, send_from_directory
import heapq

app = Flask(__name__)

# Graph structure
graph = {
    'A': [('B', 1), ('C', 4), ('E', 10)],
    'B': [('C', 2), ('D', 5), ('F', 7)],
    'C': [('D', 1)],
    'D': [('G', 3)],
    'E': [('B', 3), ('G', 1)],
    'F': [('G', 2)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 1,
    'E': 5,
    'F': 3,
    'G': 0
}

def ucs(start, goal):
    queue = [(0, start, [])]
    best_g = {}
    steps = []
    final_path = []

    while queue:
        g, node, path = heapq.heappop(queue)
        steps.append({'node': node, 'cost': g, 'path': path + [node]})

        if node == goal:
            final_path = path + [node]
            break

        if node in best_g and g > best_g[node]:
            continue

        best_g[node] = g

        for neighbor, weight in graph.get(node, []):
            new_g = g + weight
            heapq.heappush(queue, (new_g, neighbor, path + [node]))

    return {"steps": steps, "final_path": final_path}

def greedy(start, goal):
    queue = [(heuristic[start], start, [])]
    visited = set()
    steps = []
    final_path = []

    while queue:
        h, node, path = heapq.heappop(queue)
        steps.append({'node': node, 'h': h, 'path': path + [node]})

        if node == goal:
            final_path = path + [node]
            break

        if node in visited:
            continue
        visited.add(node)

        for neighbor, weight in graph.get(node, []):
            if neighbor not in visited:
                heapq.heappush(queue, (heuristic[neighbor], neighbor, path + [node]))

    return {"steps": steps, "final_path": final_path}

def astar(start, goal):
    queue = [(heuristic[start], 0, start, [])]
    best_g = {}
    steps = []
    final_path = []

    while queue:
        f, g, node, path = heapq.heappop(queue)
        steps.append({'node': node, 'f': f, 'g': g, 'path': path + [node]})

        if node == goal:
            final_path = path + [node]
            break

        if node in best_g and g > best_g[node]:
            continue

        best_g[node] = g

        for neighbor, weight in graph.get(node, []):
            new_g = g + weight
            new_f = new_g + heuristic[neighbor]
            heapq.heappush(queue, (new_f, new_g, neighbor, path + [node]))

    return {"steps": steps, "final_path": final_path}

@app.route('/')
def serve_index():
    return send_from_directory('static', 'index.html')

@app.route('/api/search')
def api_search():
    algo = request.args.get('algo', 'ucs')
    start = request.args.get('start', 'A')
    goal = request.args.get('goal', 'G')

    if algo == 'ucs':
        result = ucs(start, goal)
    elif algo == 'greedy':
        result = greedy(start, goal)
    elif algo == 'astar':
        result = astar(start, goal)
    else:
        result = {"steps": [], "final_path": []}

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
