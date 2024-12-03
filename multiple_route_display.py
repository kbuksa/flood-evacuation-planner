#finding MCDA for route selection - extension of Task 8
#find all possible paths using NetworkX first

# URL reference for MCDA: https://www.analyticsvidhya.com/blog/2023/05/multi-criteria-decision-making-using-ahp-in-python/

import geopandas as gpd
import matplotlib.pyplot as plt
import networkx as nx
import json

class MCDARouteSelection:
    '''
    Shows users multiple routes available and overlays them on a map.
    ''' 
    def __init__(self, json_file, road_shapefile, node_shapefile, map_shapefile):
        with open(json_file, "r") as file:
            road_data = json.load(file)
        self.road_links = road_data["roadlinks"]
        self.graph = self.create_graph()

        # Load shapefiles using geopandas (no need for shapely directly)
        self.road_gdf = gpd.read_file(road_shapefile)
        self.node_gdf = gpd.read_file(node_shapefile)
        self.map_gdf = gpd.read_file(map_shapefile)

    def create_graph(self):
        G = nx.Graph()
        for link_id, link_attrs in self.road_links.items():
            start = link_attrs["start"]
            end = link_attrs["end"]
            weight = link_attrs["length"]
            coords = link_attrs["coords"]  # Get the coordinates of the road link

            # Add coordinates to the graph nodes (start and end)
            if start not in G.nodes:
                G.add_node(start, coords=coords[0])  # Use the first coordinate as the node's location
            if end not in G.nodes:
                G.add_node(end, coords=coords[-1])  # Use the last coordinate as the node's location

            # Add the edge between the nodes
            G.add_edge(start, end, fid=link_id, weight=weight)
        return G

    def visualize_routes(self, routes, start_node):
        fig, ax = plt.subplots(figsize=(10, 8))

        # Plot the map as background
        self.map_gdf.plot(ax=ax, color='lightgray')

        # Plot roads from the shapefile
        self.road_gdf.plot(ax=ax, color='gray', linewidth=0.8)

        # Plot nodes from the shapefile
        self.node_gdf.plot(ax=ax, color='red', markersize=10, label="Nodes")

        # Use a circular layout for the graph
        pos = nx.circular_layout(self.graph)

        # Draw the graph with nodes and edges
        nx.draw(self.graph, pos, ax=ax, with_labels=True, node_size=500, node_color="lightblue", alpha=0.6)

        # Define the colors for the routes
        colors = ["blue", "green", "orange"]

        # Show only up to 3 routes (including the best route)
        for i, route in enumerate(routes[:3]):  # Limit to 3 routes
            if len(route) > 1:  # Ensure the route has at least 2 nodes to form an edge
                edges = [(route[j], route[j + 1]) for j in range(len(route) - 1)]
                nx.draw_networkx_edges(self.graph, pos, edgelist=edges, edge_color=colors[i % len(colors)], width=3, ax=ax, label=f"Route {i+1}")

        # Highlight the best route (if available)
        if routes:
            best_route = routes[0]  # Consider the first route as the best route
            if len(best_route) > 1:  # Ensure the best route has at least 2 nodes to form an edge
                best_edges = [(best_route[j], best_route[j + 1]) for j in range(len(best_route) - 1)]
                nx.draw_networkx_edges(self.graph, pos, edgelist=best_edges, edge_color="black", width=3, ax=ax, label="Best Route")

        # Add legend and title
        ax.set_title(f"Evacuation Routes from {start_node}")
        ax.legend(loc="upper left", fontsize=10)
        plt.show()

# Example usage with shapefiles
def test():
    # Specify the path to your shapefiles
    road_shapefile = "/Users/azrahusaini/Downloads/Material 2/roads/links.shp"
    node_shapefile = "/Users/azrahusaini/Downloads/Material 2/roads/nodes.shp"
    map_shapefile = "/Users/azrahusaini/Downloads/Material 2/roads/isle_of_wight.shp"
    
    json_file = "/Users/azrahusaini/Downloads/Material 2/itn/solent_itn.json"

    # Create an instance of MCDARouteSelection
    route_selector = MCDARouteSelection(json_file, road_shapefile, node_shapefile, map_shapefile)

    # User's location (replace with actual coordinates)
    user_location = (435081.732, 85989.224)

    # Test: Find and visualize routes from user's location
    route_selector.find_and_visualize_routes(user_location)

# Run the test function
if __name__ == '__main__':
    test()
