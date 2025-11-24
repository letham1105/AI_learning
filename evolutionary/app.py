from flask import Flask, jsonify, send_from_directory
import random

app = Flask(__name__, static_folder='static')

# Dữ liệu món ăn
foods = [
    {"name": "Ức gà", "calo": 200, "protein": 30, "cost": 20},
    {"name": "Cơm trắng", "calo": 250, "protein": 4, "cost": 5},
    {"name": "Trứng luộc", "calo": 70, "protein": 6, "cost": 4},
    {"name": "Sữa chua", "calo": 100, "protein": 5, "cost": 6},
    {"name": "Bông cải xanh", "calo": 50, "protein": 3, "cost": 3},
    {"name": "Cá hồi", "calo": 300, "protein": 25, "cost": 30},
    {"name": "Yến mạch", "calo": 150, "protein": 5, "cost": 6},
    {"name": "Chuối", "calo": 90, "protein": 1, "cost": 3}
]

def evaluate(individual):
    total_calo = sum(foods[i]["calo"] for i in range(8) if individual[i] == 1)
    total_protein = sum(foods[i]["protein"] for i in range(8) if individual[i] == 1)
    total_cost = sum(foods[i]["cost"] for i in range(8) if individual[i] == 1)

    penalty = 0
    if total_calo < 1800:
        penalty += (1800 - total_calo)
    elif total_calo > 2000:
        penalty += (total_calo - 2000)
    if total_protein < 50:
        penalty += (50 - total_protein) * 10

    fitness = max(1, 1000 - total_cost - penalty)
    return fitness, total_calo, total_protein, total_cost


def evolve():
    population = [[random.randint(0, 1) for _ in range(8)] for _ in range(20)]
    best = None
    history = []

    max_generations = 50
    no_improve_limit = 5
    no_improve_count = 0
    prev_best_fitness = -1

    for gen in range(max_generations):
        scored = [(ind, *evaluate(ind)) for ind in population]
        scored.sort(key=lambda x: x[1], reverse=True)
        best = scored[0]

        history.append({
            "generation": gen + 1,
            "menu": [foods[i]["name"] for i in range(8) if best[0][i] == 1],
            "calo": best[2],
            "protein": best[3],
            "cost": best[4],
            "fitness": best[1]
        })

        # Kiểm tra hội tụ
        if best[1] == prev_best_fitness:
            no_improve_count += 1
        else:
            no_improve_count = 0
            prev_best_fitness = best[1]

        if no_improve_count >= no_improve_limit:
            break

        # Sinh thế hệ mới
        survivors = [x[0] for x in scored[:6]]
        next_gen = survivors[:2]

        while len(next_gen) < 20:
            p1, p2 = random.sample(survivors, 2)
            cut = random.randint(1, 6)
            child = p1[:cut] + p2[cut:]
            mutate_idx = random.randint(0, 7)
            child[mutate_idx] = 1 - child[mutate_idx]
            next_gen.append(child)

        population = next_gen

    return {
        "best": history[-1],
        "history": history
    }


@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/optimize")
def optimize():
    return jsonify(evolve())

if __name__ == "__main__":
    app.run(debug=True)
