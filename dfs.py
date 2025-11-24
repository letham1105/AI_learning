#dfs
from collections import defaultdict
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.animation import FuncAnimation

class Graph:
    def __init__(self, vertices):
        self.vertices = vertices
        self.adjLists = defaultdict(list)
        self.visited = [False] * vertices

    def addEdge(self, src, dest):
        self.adjLists[src].append(dest)

    def DFS(self, vertex):
        self.visited[vertex] = True
        print(vertex, end=" ")

        for adj in self.adjLists[vertex]:
            if not self.visited[adj]:
                self.DFS(adj)

def visualize_graph(edges, traversal_path, title):
    G = nx.DiGraph()
    G.add_edges_from(edges)

    pos = nx.spring_layout(G)
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color="lightblue", edge_color="gray", node_size=2000, font_size=15)
    nx.draw_networkx_nodes(G, pos, nodelist=traversal_path, node_color="orange")
    plt.title(title)
    plt.show()

def visualize_dfs_step_by_step(edges, traversal_path, title):
    G = nx.DiGraph()
    G.add_edges_from(edges)
    pos = nx.spring_layout(G)

    fig, ax = plt.subplots(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color="lightblue", edge_color="gray", node_size=2000, font_size=15)

    stack = []
    visited_nodes = []

    def update(frame):
        ax.clear()
        nx.draw(G, pos, with_labels=True, node_color="lightblue", edge_color="gray", node_size=2000, font_size=15)
        if frame < len(traversal_path):
            visited_nodes.append(traversal_path[frame])
            stack.append(traversal_path[frame])
        nx.draw_networkx_nodes(G, pos, nodelist=visited_nodes, node_color="orange")
        ax.set_title(f"{title} - Step {frame + 1}\nStack: {stack}")

    ani = FuncAnimation(fig, update, frames=len(traversal_path), interval=1000, repeat=False)
    plt.show()

# DFS visualization
edges = [(0, 7), (0, 2), (1, 3), (1, 4), (2, 5), (2, 1), (3, 6)]
dfs_path = []
def DFS_with_visualization(graph, vertex):
    graph.visited[vertex] = True
    dfs_path.append(vertex)  # Append vertex to dfs_path
    for adj in graph.adjLists[vertex]:
        if not graph.visited[adj]:
            DFS_with_visualization(graph, adj)

g = Graph(7)
for src, dest in edges:
    g.addEdge(src, dest)

DFS_with_visualization(g, 2)
visualize_graph(edges, dfs_path, "DFS Traversal Visualization")
visualize_dfs_step_by_step(edges, dfs_path, "DFS Traversal Step-by-Step")

print("Following is Depth First Traversal (starting from vertex 2):")
g.DFS(2)



#bfs
from collections import deque

class Graph:
    def __init__(self, v):
        self.V = v
        self.adj = [deque() for _ in range(v)]

    def add_edge(self, v, w):
        self.adj[v].append(w)

    def bfs(self, s):
        visited = [False] * self.V
        queue = deque()

        visited[s] = True
        queue.append(s)

        while queue:
            s = queue.popleft()
            print(s, end=" ")

            for n in self.adj[s]:
                if not visited[n]:
                    visited[n] = True
                    queue.append(n)

bfs_path = []
def bfs_with_visualization(graph, s):
    visited = [False] * graph.V
    queue = deque()

    visited[s] = True
    queue.append(s)
    bfs_path.append(s)  # Append starting vertex to bfs_path

    while queue:
        s = queue.popleft()
        for n in graph.adj[s]:
            if not visited[n]:
                visited[n] = True
                queue.append(n)
                bfs_path.append(n)  # Append visited vertex to bfs_path

def visualize_bfs_step_by_step(edges, traversal_path, title):
    G = nx.DiGraph()
    G.add_edges_from(edges)
    pos = nx.spring_layout(G)

    fig, ax = plt.subplots(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color="lightblue", edge_color="gray", node_size=2000, font_size=15)

    queue = []
    visited_nodes = []

    def update(frame):
        ax.clear()
        nx.draw(G, pos, with_labels=True, node_color="lightblue", edge_color="gray", node_size=2000, font_size=15)
        if frame < len(traversal_path):
            visited_nodes.append(traversal_path[frame])
            queue.append(traversal_path[frame])
        nx.draw_networkx_nodes(G, pos, nodelist=visited_nodes, node_color="orange")
        ax.set_title(f"{title} - Step {frame + 1}\nQueue: {queue}")

    ani = FuncAnimation(fig, update, frames=len(traversal_path), interval=1000, repeat=False)
    plt.show()

if __name__ == "__main__":
    graph = Graph(7)

    graph.add_edge(0, 7)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(1, 4)
    graph.add_edge(2, 5)
    graph.add_edge(2, 1)
    graph.add_edge(3, 6)

    print("Following is Breadth First Traversal (starting from vertex 2):")
    graph.bfs(2)
    visualize_graph(edges, bfs_path, "BFS Traversal Visualization")
    visualize_bfs_step_by_step(edges, bfs_path, "BFS Traversal Step-by-Step")
