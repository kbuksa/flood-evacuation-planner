# application of Djikstra's algorithm to find best route and alternative routes
# read from shp files of roads, nodes, elevation and map
# ensure that it is visualised on map
# test the function

import json
import geopandas as gpd
import numpy as np
from rtree import index
import networkx as nx
import matplotlib.pyplot as plt

class MultipleRoutes():
    '''
    Show users alternative routes displayed on the map of Isle of Wight.
    Utilises the concept of random weights to get alternative routes.
    '''
    def __init__(self, json_file, elevation_file, node_shapefile, map_shapefile, road_shapefile):
        with open(json_file, "r") as file:
            road_data = json.load(file)
        self.road_links = road_data["roadlinks"]
        self.graph = self.create_graph()

        self.road_gdf = gpd.read_file(road_shapefile)
        self.node_gdf = gpd.read_file(node_shapefile)
        self.map_gdf = gpd.read_file(map_shapefile)

        self.elevation_data = self.load_elevation_data(elevation_file)
        
        # Json file with itn nodes loaded with json package
        # Shapefiles loaded using geopandas for roads and nodes visuals
        # elevation file initialise for weightings to show alternative routes.
        
    def load_elevation_data(self, elevation_file):
        '''
        Elevation asc file is loaded as taught in lecture
        '''
        elevation_data = []
        with open(elevation_file, "r") as file:
            for _ in range(6): # Skip the first 6 lines of metadata
                file.readline()
            for line in file:
                elevation_data.append([float(x) for x in line.split()])
        return np.array(elevation_data)
    
    def get_highest_elevation(self):
        max_elevation = np.max(self.elevation_data)
        max_index = np.unravel_index(np.argmax(self.elevation_data), 
                                     self.elevation_data.shape)
        return max_index
        # Return x and y coordinates
    
    # Reference for np reading of max elevation:
    # https://realpython.com/numpy-max-maximum/

    def find_nearest_node(self, point):
        '''
        Rtree indexing format as taught in lecture
        '''
        if not hasattr (self, 'spatial_index'):
            self.spatial_index = index.Index()
            for idx, row in self.node_gdf.iterrows():
                geom = row.geometry
                x , y = geom.x, geom.y
                self.spatial_index.insert(idx, (x,y,x,y))
        
        nearest_idx = list(self.spatial_index.nearest((point[0], point [1], point [0], point [1]), 1)) [0]

        return self.node_gdf.iloc[nearest_idx]['fid']
    
    # URL reference for spatial index insert:
    # https://rtree.readthedocs.io/en/latest/class.html#rtree.index.Index
    # Utilised geometry to extract x and y coordinates from the geometry column

    def create_graph(self):
        '''
        Graph representation as taught in lecture
        '''
        G = nx.Graph()
        for link_id, link_attrs in self.road_links.items():
            start = link_attrs["start"]
            end = link_attrs["end"]
            weight = link_attrs["length"]
            coords = tuple(link_attrs["coords"]) 
            #converted to tuple to make them hashable

            if start not in G.nodes:
                 G.add_node(start, coords=tuple(coords[0]))
            if end not in G.nodes:
                 G.add_node(end, coords=tuple(coords[-1]))
            
            G.add_edge(start, end, fid=link_id, weight=weight)
        return G
    
    # ChatGPT used for debugging in tuple conversion (lines 78-83)
    
    def calculate_weight(self, graph, edge, speed_kmh=5):
        '''
        Calculate weight of edges using Naismith's rule.
        '''
        speed_mps = speed_kmh * 1000/3600
        # Converted speed from km/h to mps for ease of formulation
        # Used ChatGPT for assistance on code design of Naismith's Rule

        start_node, end_node = edge
        start_elevation = graph.nodes[start_node].get('elevation', 0)
        end_elevation = graph.nodes[end_node].get('elevation', 0)

        length = graph.edges[start_node, end_node].get('length', 0)

        ascent = max(0, end_elevation - start_elevation)
        # Accepts only positive elevation change

        time = (length/speed_mps) + (ascent/10) * 60
        return time
    
    # URL reference on Naismith's Code formulation and understanding:
    # https://medium.com/@sunside/naismith-aitken-langmuir-tranter-and-tobler-modeling-hiking-speed-4ff3937e6898

    def update_weights(self, graph):
        for edge in graph.edges:
            weight = self.calculate_weight(graph, edge)
            graph.edges[edge]['weight'] = weight

    def get_route(self, graph, start_node, end_node):
        self.update_weights(graph)
        route = nx.shortest_path(graph, source = start_node, target = end_node, 
                                 weight = 'weight')
        return route
    
    def visualise_routes(self, routes, start_node, highest_point):
        # URL reference on visualiation using networkx:
        # https://www.geeksforgeeks.org/python-visualize-graphs-generated-in-networkx-using-matplotlib/
        start_coords = tuple(self.graph.nodes[start_node]['coords'])
        highest_coords = tuple(self.graph.nodes[highest_point]['coords'])

        fig, ax = plt.subplots(figsize=(15,10)) #Set for better visualtion

        self.map_gdf.plot(ax=ax, color='white', edgecolor='black', 
                          label="Map")
        self.road_gdf.plot(ax=ax, color='lightgray', linewidth=0.5, alpha=0.5, 
                           label="Roads")
        self.node_gdf.plot(ax=ax, color='lightgray', markersize=5, alpha=0.6, 
                           label="Nodes")
        
        pos = {node: tuple(data['coords']) for node, data in self.graph.nodes(data=True)}
        # Utilised ChatGPT for graph visualisation setup

        nx.draw_networkx_edges(self.graph, pos, ax=ax, edge_color="lightgray", alpha=0.3, width=0.5)

        #Highlight other routes visualised in different colours
        colors = ["blue", "green", "orange"]
        for i, route in enumerate(routes[:3]):
            edges = [(route[j], route[j+1]) for j in range (len(route) - 1)]
            nx.draw_networkx_edges(
                self.graph, pos, edgelist=edges,
                edge_color=colors[i % len(colors)], width=3, alpha=0.8, ax=ax,
                label=f"Route {i+1}" if i > 0 else None
            )
        # Used ChatGPT to debug in lines 143-148

        if routes:
            best_route = routes[0]
            best_edges = [(best_route[j], best_route[j + 1]) for j in range 
                          (len(best_route) - 1)]
            nx.draw_networkx_edges(self.graph, pos, edgelist=best_edges,
                                   edge_color="red", width=3, ax=ax, 
                                   label="Best Route")
        # Best route highlighted in map (first in the list)

        ax.scatter(*start_coords, color='blue', s=100, label="Start Node", 
                   edgecolor="black")
        ax.scatter(*highest_coords, color='green', s=100, label="Highest Point", 
                   edgecolor="black")
        # Visualise start node and end node (i.e highest point) 
        # URL reference of networkx documentation for visusaliation of nodes using nodes:
        # https://pypi.org/project/networkx/

        minx, miny, maxx, maxy = self.map_gdf.total_bounds
        minx = min(minx, start_coords[0], highest_coords[0])
        miny = min(miny, start_coords[1], highest_coords[1])
        maxx = max(maxx, start_coords[0], highest_coords[0])
        maxy = max(maxy, start_coords[1], highest_coords[1])
        ax.set_xlim(minx, maxx)
        ax.set_ylim(miny, maxy)
        # Used ChatGPT to assist on alignment of maps to enhance visualisation
        # from lines 175 to 182

        ax.legend(loc="upper left", fontsize=10)
        ax.set_aspect('equal')
        ax.set_title("Evacuation Routes to the Highest Point")
        plt.show()

    def test(self, user_location):
        #Find highest elevation point in the elvation data
        highest_point_coords = self.get_highest_elevation()

        #Find nearest node to the highest elevation point
        highest_node_id = self.find_nearest_node(highest_point_coords)

        #Find the nearest node to the user's location
        start_node_id = self.find_nearest_node(user_location)

        #Generate multiple routes (i.e up to 3 alternative routes)
        routes = []
        for _ in range(3):
            graph_copy = self.graph.copy()
            self.update_weights(graph_copy)
            for edge in graph_copy.edges:
                graph_copy.edges[edge]['weight'] += np.random.uniform(5)
            route = nx.shortest_path(graph_copy, source=start_node_id, target=highest_node_id, weight='weight')
            routes.append(route)
            # Utilised ChatGPT to assist in debugging on formualtion of alternative routes
            # URL reference for assistance on random weightings for alternative routes:
            # https://stackoverflow.com/questions/31804117/how-to-create-a-random-networkx-graph-with-random-weights
            # https://stackoverflow.com/questions/3679694/a-weighted-version-of-random-choice


        #Visualise all routes on the map
        self.visualise_routes(routes, start_node_id, highest_node_id)


#Test with main program
def main():
    road_shapefile = "/Users/azrahusaini/Downloads/Material 2/roads/links.shp"
    node_shapefile = "/Users/azrahusaini/Downloads/Material 2/roads/nodes.shp"
    map_shapefile = "/Users/azrahusaini/Downloads/Material 2/shape/isle_of_wight.shp"
    elevation_file = "/Users/azrahusaini/Downloads/Material 2/elevation/SZ.asc"
    json_file = "/Users/azrahusaini/Downloads/Material 2/itn/solent_itn.json"

    #Create instance for multiple routes (Debugged with ChatGPT on order of argument)
    route_selector = MultipleRoutes(json_file, elevation_file, node_shapefile, map_shapefile, road_shapefile)

    #Test with user's location in Task 8
    user_location = (439619, 85800)

    #Find and visualise all possible routes from user's location)
    route_selector.test(user_location)

if __name__ == '__main__':
    main()