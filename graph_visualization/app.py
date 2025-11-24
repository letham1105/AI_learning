# from flask import Flask, jsonify, request, send_from_directory
# from collections import deque

# app = Flask(__name__)

# graph = {
#     0: [1, 2],
#     1: [2, 4],
#     2: [5],
#     3: [5],
#     4: [6],
#     5: [6, 7],
#     6: [2],
#     7: []
# }

# def dfs_with_steps(start):
#     visited = set()
#     parent = {}
#     steps = []
#     stack = [start]

#     while stack:
#         current = stack.pop()
#         if current not in visited:
#             visited.add(current)
#             steps.append({
#                 "node": current,
#                 "visited": list(visited),
#                 "parent": dict(parent),
#                 "stack": stack.copy(),
#                 "queue": []  # Để frontend không lỗi
#             })
#             for neighbor in graph.get(current, []):
#                 if neighbor not in visited:
#                     parent[neighbor] = current
#                     stack.append(neighbor)
#     return steps

# def bfs_with_steps(start):
#     visited = set()
#     parent = {}
#     steps = []
#     queue = deque([start])
#     visited.add(start)

#     while queue:
#         current = queue.popleft()
#         steps.append({
#             "node": current,
#             "visited": list(visited),
#             "parent": dict(parent),
#             "queue": list(queue),
#             "stack": []  # Để frontend không lỗi
#         })
#         for neighbor in graph.get(current, []):
#             if neighbor not in visited:
#                 visited.add(neighbor)
#                 parent[neighbor] = current
#                 queue.append(neighbor)
#     return steps

# @app.route("/")
# def index():
#     return send_from_directory('static', 'index.html')

# @app.route("/api/traversal")
# def api_traversal():
#     start = int(request.args.get('start', 0))
#     algo = request.args.get('algo', 'dfs')
#     if algo == 'dfs':
#         steps = dfs_with_steps(start)
#     else:
#         steps = bfs_with_steps(start)
#     return jsonify(steps)

# if __name__ == "__main__":
#     app.run(debug=True)
# from flask import Flask, jsonify, request, send_from_directory
# from collections import deque

# app = Flask(__name__)

# graph = {
#     0: [1, 2],
#     1: [2, 4],
#     2: [5],
#     3: [5],
#     4: [6],
#     5: [6, 7],
#     6: [2],
#     7: []
# }

# def dfs_with_steps(start, end):
#     visited = set()
#     parent = {}
#     steps = []
#     stack = [start]

#     while stack:
#         current = stack.pop()
#         if current not in visited:
#             visited.add(current)
#             steps.append({
#                 "node": current,
#                 "visited": list(visited),
#                 "parent": dict(parent),
#                 "stack": stack.copy(),
#                 "queue": []  # Để frontend không lỗi
#             })
#             if current == end:
#                 break
#             for neighbor in reversed(graph.get(current, [])):
#                 if neighbor not in visited:
#                     parent[neighbor] = current
#                     stack.append(neighbor)
#     return steps

# def bfs_with_steps(start, end):
#     visited = set()
#     parent = {}
#     steps = []
#     queue = deque([start])
#     visited.add(start)

#     while queue:
#         current = queue.popleft()
#         steps.append({
#             "node": current,
#             "visited": list(visited),
#             "parent": dict(parent),
#             "queue": list(queue),
#             "stack": []  # Để frontend không lỗi
#         })
#         if current == end:
#             break
#         for neighbor in graph.get(current, []):
#             if neighbor not in visited:
#                 visited.add(neighbor)
#                 parent[neighbor] = current
#                 queue.append(neighbor)
#     return steps

# @app.route("/")
# def index():
#     return send_from_directory('static', 'index.html')

# @app.route("/api/traversal")
# def api_traversal():
#     start = int(request.args.get('start', 0))
#     end = request.args.get('end')
#     algo = request.args.get('algo', 'dfs')
#     end = int(end) if end is not None else None

#     if algo == 'dfs':
#         steps = dfs_with_steps(start, end)
#     else:
#         steps = bfs_with_steps(start, end)
#     return jsonify(steps)

# if __name__ == "__main__":
#     app.run(debug=True)
from flask import Flask, jsonify, request, send_from_directory
from collections import deque

app = Flask(__name__)

graph = {
    0: [1, 2],
    1: [2, 4],
    2: [5],
    3: [5],
    4: [6],
    5: [6, 7],
    6: [2],
    7: []
}

def log_step(action, current, stack, parent, visited, steps, queue=None):
    steps.append({
        "action": action,
        "node": current,
        "visited": list(visited),
        "parent": dict(parent),
        "stack": stack.copy(),
        "queue": list(queue) if queue is not None else []
    })

def dfs_with_steps(start, end=None):
    visited = set()
    parent = {}
    steps = []
    stack = []

    stack.append(start)
    log_step('Push', start, stack, parent, visited, steps)

    while stack:
        current = stack.pop()
        log_step('Pop', current, stack, parent, visited, steps)

        if current not in visited:
            visited.add(current)
            log_step('Visit', current, stack, parent, visited, steps)

            if end is not None and current == end:
                break

            for neighbor in graph.get(current, []):
                if neighbor not in visited:
                    parent[neighbor] = current
                    stack.append(neighbor)
                    log_step('Push', neighbor, stack, parent, visited, steps)
    return steps

def bfs_with_steps(start, end=None):
    visited = set()
    parent = {}
    steps = []
    queue = deque()

    queue.append(start)
    log_step('Enqueue', start, [], parent, visited, steps, queue)

    while queue:
        current = queue.popleft()
        log_step('Dequeue', current, [], parent, visited, steps, queue)

        if current not in visited:
            visited.add(current)
            log_step('Visit', current, [], parent, visited, steps, queue)

            if end is not None and current == end:
                break

            for neighbor in graph.get(current, []):
                if neighbor not in visited and neighbor not in queue:
                    parent[neighbor] = current
                    queue.append(neighbor)
                    log_step('Enqueue', neighbor, [], parent, visited, steps, queue)
    return steps

@app.route("/")
def index():
    return send_from_directory('static', 'index.html')

@app.route("/api/traversal")
def api_traversal():
    start = int(request.args.get('start', 0))
    end = request.args.get('end')
    end = int(end) if end else None
    algo = request.args.get('algo', 'dfs')

    if algo == 'dfs':
        steps = dfs_with_steps(start, end)
    elif algo == 'bfs':
        steps = bfs_with_steps(start, end)
    else:
        steps = []

    return jsonify(steps)

if __name__ == "__main__":
    app.run(debug=True)
