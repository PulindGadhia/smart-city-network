import networkx as nx
import matplotlib.pyplot as plt
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


class SmartCityNetwork:
    def __init__(self):
        self.graph = nx.Graph()
        logging.info("System Initialized")

    # -------------------------------
    # GRAPH CREATION
    # -------------------------------
    def create_graph(self):
        nodes = [
            "Central Hub", "Hospital", "University", "Tech Park",
            "Airport", "Market", "Residential A", "Residential B"
        ]

        edges = [
            ("Central Hub", "Hospital", 4),
            ("Central Hub", "University", 6),
            ("Central Hub", "Tech Park", 5),
            ("Central Hub", "Market", 3),
            ("Central Hub", "Residential A", 7),
            ("Central Hub", "Airport", 12),
            ("Hospital", "Residential A", 5),
            ("Hospital", "Residential B", 8),
            ("University", "Tech Park", 4),
            ("University", "Residential B", 6),
            ("Tech Park", "Airport", 9),
            ("Market", "Residential A", 4),
            ("Market", "Residential B", 5),
            ("Residential A", "Residential B", 3)
        ]

        self.graph.add_nodes_from(nodes)

        for u, v, w in edges:
            self.graph.add_edge(u, v, weight=w)

        logging.info("Graph created successfully")

    # -------------------------------
    # DEGREE ANALYSIS
    # -------------------------------
    def analyze_degree(self):
        degrees = dict(self.graph.degree())

        print("\n=== DEGREE ANALYSIS ===")
        for node, deg in sorted(degrees.items(), key=lambda x: x[1], reverse=True):
            print(f"{node:<20} : {deg}")

    # -------------------------------
    # HANDSHAKING THEOREM
    # -------------------------------
    def handshaking_theorem(self):
        total_degree = sum(dict(self.graph.degree()).values())
        edges = self.graph.number_of_edges()

        print("\n=== HANDSHAKING THEOREM ===")
        print(f"Sum of Degrees = {total_degree}")
        print(f"2 × Number of Edges = {2 * edges}")

    # -------------------------------
    # BFS TRAVERSAL
    # -------------------------------
    def bfs(self, start):
        visited = set()
        queue = [start]

        print("\n=== BFS TRAVERSAL ===")
        while queue:
            node = queue.pop(0)
            if node not in visited:
                print(node, end=" → ")
                visited.add(node)
                queue.extend(self.graph.neighbors(node))
        print()

    # -------------------------------
    # MANUAL DIJKSTRA
    # -------------------------------
    def dijkstra_manual(self, source):
        distances = {node: float('inf') for node in self.graph.nodes()}
        distances[source] = 0
        visited = set()

        while len(visited) < len(self.graph.nodes()):
            current = min(
                (node for node in self.graph.nodes() if node not in visited),
                key=lambda node: distances[node]
            )

            visited.add(current)

            for neighbor in self.graph.neighbors(current):
                weight = self.graph[current][neighbor]['weight']
                if distances[current] + weight < distances[neighbor]:
                    distances[neighbor] = distances[current] + weight

        return distances

    # -------------------------------
    # SHORTEST PATH
    # -------------------------------
    def shortest_path(self, source, target):
        try:
            path = nx.dijkstra_path(self.graph, source, target, weight='weight')
            distance = nx.dijkstra_path_length(self.graph, source, target, weight='weight')

            print("\n=== SHORTEST PATH ===")
            print(f"{source} → {target}")
            print("Path:", " → ".join(path))
            print("Distance:", distance, "km")

            print("\nDistances from source (Manual Dijkstra):")
            distances = self.dijkstra_manual(source)
            for node, dist in distances.items():
                print(f"{node:<20} : {dist}")

            return path

        except:
            print("Error in path calculation")
            return None

    # -------------------------------
    # CONNECTIVITY CHECK
    # -------------------------------
    def check_connectivity(self):
        print("\n=== CONNECTIVITY ===")

        if nx.is_connected(self.graph):
            print("Graph is CONNECTED")
        else:
            print("Graph is NOT CONNECTED")

    # -------------------------------
    # VISUALIZATION
    # -------------------------------
    def visualize(self, path=None):
        pos = nx.spring_layout(self.graph, seed=42)

        degrees = dict(self.graph.degree())
        colors = []

        for node in self.graph.nodes():
            if degrees[node] >= 5:
                colors.append("red")
            elif degrees[node] >= 3:
                colors.append("orange")
            else:
                colors.append("skyblue")

        plt.figure(figsize=(12, 8))
        nx.draw(self.graph, pos, with_labels=True,
                node_color=colors, node_size=2000)

        labels = nx.get_edge_attributes(self.graph, 'weight')
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=labels)

        if path:
            edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
            nx.draw_networkx_edges(self.graph, pos,
                                   edgelist=edges,
                                   edge_color='red',
                                   width=4)

        plt.title("Smart City Network")
        plt.savefig("smart_city_network.png")
        plt.show()


# -------------------------------
# MAIN PROGRAM
# -------------------------------
def main():
    system = SmartCityNetwork()

    system.create_graph()
    system.analyze_degree()
    system.handshaking_theorem()

    system.bfs("Central Hub")

    # User Input
    source = input("\nEnter source location: ")
    target = input("Enter destination location: ")

    path = system.shortest_path(source, target)

    system.check_connectivity()
    system.visualize(path)


if __name__ == "__main__":
    main()