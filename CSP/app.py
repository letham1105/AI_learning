# --- app.py ---
from flask import Flask, jsonify, request, send_from_directory
from copy import deepcopy

app = Flask(__name__, static_folder='static')

# Utility Functions
def get_subgrid_size(n):
    if n == 6:
        return 2, 3
    elif n == 4:
        return 2, 2
    elif n == 9:
        return 3, 3
    return 1, n

def is_valid(puzzle, row, col, num):
    size = len(puzzle)
    for i in range(size):
        if puzzle[row][i] == num or puzzle[i][col] == num:
            return False
    sub_h, sub_w = get_subgrid_size(size)
    start_row, start_col = row - row % sub_h, col - col % sub_w
    for i in range(sub_h):
        for j in range(sub_w):
            if puzzle[start_row + i][start_col + j] == num:
                return False
    return True

def find_empty(puzzle):
    size = len(puzzle)
    for i in range(size):
        for j in range(size):
            if puzzle[i][j] == 0:
                return i, j
    return None

def get_domain(puzzle, row, col):
    size = len(puzzle)
    return [num for num in range(1, size + 1) if is_valid(puzzle, row, col, num)]

# Solvers
def solve_backtracking(puzzle):
    steps = []
    size = len(puzzle)
    def backtrack():
        empty = find_empty(puzzle)
        if not empty:
            return True
        row, col = empty
        for num in range(1, size + 1):
            if is_valid(puzzle, row, col, num):
                puzzle[row][col] = num
                steps.append({'row': row, 'col': col, 'value': num})
                if backtrack():
                    return True
                puzzle[row][col] = 0
                steps.append({'row': row, 'col': col, 'value': 0})
        return False
    solved = backtrack()
    return solved, puzzle, steps

def solve_forward_checking(puzzle):
    steps = []
    size = len(puzzle)
    def forward():
        empty = find_empty(puzzle)
        if not empty:
            return True
        row, col = empty
        domain = get_domain(puzzle, row, col)
        for num in domain:
            puzzle[row][col] = num
            steps.append({'row': row, 'col': col, 'value': num})
            if forward():
                return True
            puzzle[row][col] = 0
            steps.append({'row': row, 'col': col, 'value': 0})
        return False
    solved = forward()
    return solved, puzzle, steps

def solve_constraint_propagation(puzzle):
    steps = []
    size = len(puzzle)
    domains = [[get_domain(puzzle, i, j) if puzzle[i][j] == 0 else [puzzle[i][j]] for j in range(size)] for i in range(size)]

    def ac3():
        queue = [(r, c) for r in range(size) for c in range(size) if puzzle[r][c] == 0]
        while queue:
            row, col = queue.pop(0)
            domain = domains[row][col]
            new_domain = [val for val in domain if is_valid(puzzle, row, col, val)]
            if len(new_domain) != len(domain):
                domains[row][col] = new_domain
                if not new_domain:
                    return False
                for i in range(size):
                    if i != col and puzzle[row][i] == 0:
                        queue.append((row, i))
                    if i != row and puzzle[i][col] == 0:
                        queue.append((i, col))
        return True

    def backtrack_with_domain():
        empty = find_empty(puzzle)
        if not empty:
            return True
        row, col = empty
        for num in domains[row][col]:
            if is_valid(puzzle, row, col, num):
                puzzle[row][col] = num
                steps.append({'row': row, 'col': col, 'value': num})
                if backtrack_with_domain():
                    return True
                puzzle[row][col] = 0
                steps.append({'row': row, 'col': col, 'value': 0})
        return False

    if not ac3():
        return False, puzzle, steps
    solved = backtrack_with_domain()
    return solved, puzzle, steps

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/solve', methods=['POST'])
def solve():
    data = request.get_json()
    puzzle = data.get('puzzle')
    method = data.get('method', 'backtracking')
    if not puzzle:
        return jsonify({'error': 'No puzzle provided'}), 400
    puzzle_copy = deepcopy(puzzle)
    if method == 'backtracking':
        solved, solution, steps = solve_backtracking(puzzle_copy)
    elif method == 'forward':
        solved, solution, steps = solve_forward_checking(puzzle_copy)
    elif method == 'ac3':
        solved, solution, steps = solve_constraint_propagation(puzzle_copy)
    else:
        return jsonify({'error': 'Invalid method'}), 400
    return jsonify({'solved': solved, 'solution': solution, 'steps': steps})

if __name__ == '__main__':
    app.run(debug=True)
