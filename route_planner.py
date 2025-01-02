import geopandas as gpd
from rtree import index
import networkx as nx
import json
import numpy as np

class RoutePlanner:
    """
    Handles the creation of ITN nodes and shortest route calculation
    """

    def __init__(self, node_file, elevation_map, json_file):
        self.node_data = gpd.read_file(node_file)
        self.elevation = elevation_map

        # Load json ITN data for road links
        with open(json_file, "r") as file:
            road_data = json.load(file)
            self.road_links = road_data["roadlinks"]
    
    def load_elevation_data(self, elevation_file):
        '''
        Elevation asc file is loaded as taught in lecture.

        Method is taken from multiple_routes_display.py.
        '''
        elevation_data = []
        with open(elevation_file, "r") as file:
            for _ in range(6): # Skip the first 6 lines of metadata
                file.readline()
            for line in file:
                elevation_data.append([float(x) for x in line.split()])
        return np.array(elevation_data)


    def node_index_insertion(self):
        """Create an R-tree spatial index for node searching"""
        idx = index.Index()

        # Iterate over all records in road nodes dataframe & insert to index
        for n, point in self.node_data.iterrows():
            x, y = point.geometry.x, point.geometry.y
            idx.insert(n, (x, y, x, y), point)
        
        return idx
    
    def nearest_node_to_point(self, query_point):
        """
        Use given query_point to find & return nearest node coordinates
        
        Extracts the geometry to grab the x- and y- values of the node.
        Returns x and y of node.
        """
        idx = self.node_index_insertion()
        coords = (query_point.get_x(), query_point.get_y())
        nearest_node = list(idx.nearest(coords, 1, objects='raw'))[0]

        # Grab the fid and coordinates of the point
        nearest_node_fid = nearest_node['fid']
        nearest_node_geometry = nearest_node['geometry']

        # Separate the x- and y- values to use for plotting
        nearest_node_x = nearest_node_geometry.x
        nearest_node_y = nearest_node_geometry.y
        
        return nearest_node_fid, (nearest_node_x, nearest_node_y)
    
    def create_graph(self):
        """
        Create graph representation using networkx.
        
        Uses Naismith's rule for weight values.
        Method is used from the multiple_routes_display.py file.
        """
        G = nx.Graph()

        # Adding nodes and edges from the loaded ITN json
        for link_id, link_attrs in self.road_links.items():
            start = link_attrs["start"]
            end = link_attrs["end"]
            weight = link_attrs["length"]
            coords = link_attrs["coords"]

            if start not in G.nodes:
                    G.add_node(start, coords=tuple(coords[0]))
            if end not in G.nodes:
                    G.add_node(end, coords=tuple(coords[-1]))
        
            G.add_edge(start, end, fid=link_id, weight=weight)

        return G




