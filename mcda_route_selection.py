#finding MCDA for route selection - extension of Task 8
#find all possible paths using NetworkX first

# URL reference for MCDA: https://www.analyticsvidhya.com/blog/2023/05/multi-criteria-decision-making-using-ahp-in-python/

import matplotlib.pyplot as plt
import networkx as nx
import json

class MCDARouteSelection:
    '''
    Shows users multiple routes available.
    ''' 
    def __init__(self, json_file):
        with open(json_file, "r") as file:
            road_data = json.load(file)
        self.road_links = road_data["road_links"]
        self.graph = self.create_graph()

    def create_graph(self):
        G = nx.Graph()
        for link_id, link_attrs, in self.road.items():
            start = link_attrs["start"]
            end = link_attrs["end"]
            weight= link_attrs["length"]

            G.add_edge(start, end, fid=link_id, weight=weight)
        return G
    
    def find_shortest_path(self, start_node, end_node):
        return nx.shortest_path(self.graph, source = start_node, 
                                target = end_node, weight = "weight")
    
    def find_all_paths(self, start_node, end_node):
        return list(nx.all_simple_paths(self.graph, source=start_node, 
                                        target=end_node))
    
    def calculate_route_score(self, route):
        total_distance = 0
        for i in range(len(route) - 1):
            total_distance += self.graph[route[i]][route[ i + 1]] ["weight"]
        return total_distance
    
    def score_routes(self, routes):
        return {tuple(route): self.calculate_route_score(route) for route in routes}
    
    def visualise_routes(self, routes, best_route=None):
        fig, ax = plt.subplots(figsize = (10,8))
        pos = nx.spring_layout(self.graph)  # Use spring layout for visualization
        nx.draw(self.graph, pos, ax=ax, with_labels=True, node_size=500, node_color="lightblue")

        colors = ["blue", "green", "orange", "red"]
        for i, route in enumerate(routes):
            edges = [(route[j], route[j + 1]) for j in range(len(route) - 1)]
            nx.draw_networkx_edges(self.graph, pos, edgelist=edges, edge_color=colors[i % len(colors)], width=2, ax=ax)

        # Highlight the best route if provided
        if best_route:
            best_edges = [(best_route[j], best_route[j + 1]) for j in range(len(best_route) - 1)]
            nx.draw_networkx_edges(self.graph, pos, edgelist=best_edges, edge_color="green", width=3, ax=ax, label="Best Route")

        # Add legend
        ax.legend(["Route {}".format(i + 1) for i in range(len(routes))], loc="upper left")
        ax.set_title("Evacuation Routes")
        plt.show()

    def find_and_visualize_routes(self, start_node, end_node):
        # Find all paths
        all_paths = self.find_all_paths(start_node, end_node)
        # Score the paths
        scores = self.score_routes(all_paths)
        # Find the best route
        best_route = min(scores, key=scores.get)
        # Visualize
        self.visualize_routes(all_paths, best_route)

