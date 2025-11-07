import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
import matplotlib.pyplot as plt
import networkx as nx

# Step 1: City map (fully connected)
city_map = {
    'Delhi': ['Agra', 'Jaipur', 'Chandigarh'],
    'Agra': ['Delhi', 'Lucknow'],
    'Jaipur': ['Delhi', 'Udaipur'],
    'Chandigarh': ['Delhi', 'Amritsar'],
    'Lucknow': ['Agra', 'Varanasi'],
    'Udaipur': ['Jaipur', 'Ahmedabad'],
    'Amritsar': ['Chandigarh'],
    'Varanasi': ['Lucknow'],
    'Ahmedabad': ['Udaipur', 'Mumbai'],
    'Mumbai': ['Ahmedabad', 'Pune', 'Goa'],
    'Pune': ['Mumbai', 'Goa'],
    'Goa': ['Pune', 'Mumbai']
}

# Step 2: BFS Algorithm
def bfs_shortest_path(graph, start, goal):
    visited = set()
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        city = path[-1]

        if city == goal:
            return path

        if city not in visited:
            for neighbor in graph.get(city, []):
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
            visited.add(city)
    return None

# Step 3: Graph Visualization
def draw_graph(graph, path=None):
    G = nx.Graph()
    for city, neighbors in graph.items():
        for neighbor in neighbors:
            G.add_edge(city, neighbor)

    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(8,6))
    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=1000, font_size=10, font_weight='bold')

    if path:
        edges_in_path = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges_in_path, edge_color='red', width=3)
        nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='orange')
        plt.title(f"Shortest Path: {' → '.join(path)}", fontsize=12)
    else:
        plt.title("All City Connections", fontsize=12)

    plt.show()

# Step 4: Tkinter GUI
root = tk.Tk()
root.title("🗺️ City Route Finder (BFS)")
root.geometry("600x550")
root.config(bg="#f4f4f4")

tk.Label(root, text="🚗 City Route Finder using BFS", font=("Arial", 26, "bold"), bg="#f4f4f4").pack(pady=10)

frame = tk.Frame(root, bg="#f4f4f4")
frame.pack(pady=10)

tk.Label(frame, text="Start City:", bg="#f4f4f4", font=("Arial", 18)).grid(row=0, column=0, padx=10, pady=5)
tk.Label(frame, text="Destination City:", bg="#f4f4f4", font=("Arial", 18)).grid(row=1, column=0, padx=10, pady=5)

cities = list(city_map.keys())
start_city = ttk.Combobox(frame, values=cities, state="readonly", width=20)
end_city = ttk.Combobox(frame, values=cities, state="readonly", width=20)
start_city.grid(row=0, column=1, padx=10)
end_city.grid(row=1, column=1, padx=10)

output_label = tk.Label(root, text="", bg="#f4f4f4", font=("Arial", 18),
                        wraplength=500, justify="center")
output_label.pack(pady=20)

# Step 5: Functions
def find_route():
    start = start_city.get()
    end = end_city.get()

    if not start or not end:
        messagebox.showwarning("Input Error", "Please select both cities!")
        return
    if start == end:
        messagebox.showinfo("Same City", "Start and destination are the same!")
        return

    path = bfs_shortest_path(city_map, start, end)
    if path:
        route_str = " → ".join(path)
        output_label.config(text=f"✅ Shortest Path:\n{route_str}\n\n🛣️ Total Cities Travelled: {len(path) - 1}")
        draw_graph(city_map, path)
    else:
        output_label.config(text="❌ No route found between these cities.")
        draw_graph(city_map)

def show_all_routes():
    draw_graph(city_map)

# Step 6: Buttons
btn_frame = tk.Frame(root, bg="#f4f4f4")
btn_frame.pack(pady=10)

find_btn = tk.Button(btn_frame, text="Find Shortest Route", command=find_route,
                     bg="#0078D7", fg="white", font=("Arial", 11, "bold"),
                     relief="raised", padx=10, pady=5)
find_btn.grid(row=0, column=0, padx=10)

show_btn = tk.Button(btn_frame, text="Show All Routes", command=show_all_routes,
                     bg="#34A853", fg="white", font=("Arial", 11, "bold"),
                     relief="raised", padx=10, pady=5)
show_btn.grid(row=0, column=1, padx=10)

# Step 7: Show City List
routes_text = "\n".join([f"{c} → {', '.join(n)}" for c, n in city_map.items()])
routes_label = tk.Label(root, text=f"📍 Available Routes:\n{routes_text}",
                        bg="#f4f4f4", font=("Arial", 12), justify="left")
routes_label.pack(pady=10)

root.mainloop()
