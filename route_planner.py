import geopandas as gpd
from rtree import index
import networkx as nx
import json
import rasterio
import numpy as np

"""ITN node identifier and route planning module for displaying routes 
and elevation data.

This module manages the creation of ITN nodes, calculates shortest routes,
and handles elevation data for route optimization using Naismith's rule.

Handles:
- Loading all ITN nodes to index
- Identifying nearest ITN nodes to point
- Adding weights to road links to work with Naismith's rule
- Finds shortest path using weights
"""

class RoutePlanner:
    """ A class to handle route planning using ITN 
    (Integrated Transport Network) data.

    This class manages the creation of ITN nodes, calculates shortest routes,
    and handles elevation data for route optimisation using Naismith's rule.

    Attributes:
    - __road_links (dict): Dictionary holding all road link feature data
    - __elevation_data (np.array): Loaded elevation data
    - __elevation_transform (list): Transform for elevation data
    - graph (networkx.Graph): Graph representation of the road network
    - node_data (GeoDataFrame): Geographic data containing node information
    """

    def __init__(self, node_file, elevation_data, json_file):
        # Load json ITN data for road links
        with open(json_file, "r") as file:
            road_data = json.load(file)
        self.__road_links = road_data["roadlinks"]

        # Store the graph, elevation & node data
        self.__elevation_data = elevation_data[0]
        self.__elevation_transform = elevation_data[1]
        self.graph = self.create_graph()
        self.node_data = gpd.read_file(node_file)
    
    def node_index_insertion(self):
        """Create an R-tree spatial index for node searching.
        
        Uses rtree library to create a spatial index of all nodes.

        Returns:
        idx (index.Index): Spatial index containing all nodes
        """
        idx = index.Index()

        # Iterate over all records in road nodes dataframe & insert to index
        for n, point in self.node_data.iterrows():
            x, y = point.geometry.x, point.geometry.y
            idx.insert(n, (x, y, x, y), point)
        
        return idx
    
    def nearest_node_to_point(self, query_point):
        """Find the nearest node to a given query point.
        
        Extracts the geometry to grab the x- and y- values of the node.
        
        Args:
        - query_point (Point): Query point to find nearest node for
            
        Returns:
        - nearest_node_fid (str): FID of the nearest node
        - tuple: (x, y) coordinates of the nearest node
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
        """Create networkx graph representation using networkx.
        
        Uses Naismith's rule for weight values.
        Method is used from the multiple_routes_display.py file.

        Returns:
        G (networkx.Graph): Graph representation of the road network
        """
        G = nx.Graph()

        # Adding nodes and edges from the loaded ITN json
        for link_id, link_attrs in self.__road_links.items():
            start = link_attrs["start"]
            end = link_attrs["end"]
            length = link_attrs["length"]
            # ChatGPT used for debugging in tuple conversion
            coords = tuple(link_attrs["coords"])

            if start not in G.nodes:
                    G.add_node(start, coords=tuple(coords[0]))
            if end not in G.nodes:
                    G.add_node(end, coords=tuple(coords[-1]))
        
            G.add_edge(start, end, fid=link_id, length=length)

        return G
    
    def get_elevation_at_point(self, coords):
        """Get the elevation of the given coordinates.
        
        Args:
        - coords (tuple): (x, y) coordinates to get elevation for
            
        Returns:
        - float: Elevation value at the coordinates, or 0 if out of bounds
        """
        # ChatGPT used to invert the transformation matrix
        # Convert coordinates to row, col to search in elevation array
        row, col = rasterio.transform.rowcol(self.__elevation_transform, 
                                             coords[0], coords[1])

        # Check if the row, col are within raster bounds
        if (0 <= row < self.__elevation_data.shape[0]) and \
            (0 <= col < self.__elevation_data.shape[1]):
            return self.__elevation_data[row, col]
        else:
            return 0  # Default elevation if out of bounds
    
    def calculate_weight(self, edge, speed_kmh=5):
        """Calculate weight of edges using Naismith's rule.

        Args:
        - edge (tuple): (start_node, end_node) tuple identifying the edge
        - speed_kmh (float, optional): Travel speed in km/h
            
        Returns:
        - time (float): Time (seconds) to be used as weight value
        """
        speed_mps = speed_kmh * 1000/3600
        # Converted speed from km/h to mps for ease of formulation
        # Used ChatGPT for assistance on code design of Naismith's Rule
        start_node, end_node = edge

        # Get the elevation of the start and end coordinates of edge
        start_coords = self.graph.nodes[start_node]['coords']
        end_coords = self.graph.nodes[end_node]['coords']
        start_elevation = self.get_elevation_at_point(start_coords)
        end_elevation = self.get_elevation_at_point(end_coords)
        
        # Get length of edge
        length = self.graph.edges[start_node, end_node]['length']

        # Accepts only positive elevation change
        ascent = max(0, end_elevation - start_elevation)

        #Calculate the time using Naismith's Rule
        time = (length/speed_mps) + (ascent/10) * 60

        return time
    
    def update_weights(self):
        """Update all edge weights in the graph using Naismith's rule."""
        for edge in self.graph.edges:
            weight = self.calculate_weight(edge)
            self.graph.edges[edge]['weight'] = weight
    
    def get_route(self, start_node, end_node):
        """ Calculate the shortest route between two nodes.

        Args:
        - start_node (str): Starting node identifier
        - end_node (str): Ending node identifier
            
        Returns:
        - route_fids (list): List of road link data for the shortest path
        """
        self.update_weights()
        route = nx.shortest_path(self.graph, source = start_node, 
                                 target = end_node, weight = 'weight')
        
        # Get the actual road edges
        route_fids = []
        for i in range(len(route) - 1):
            start_coord = route[i]
            end_coord = route[i+1]

            # Get the edge data
            edge_data = self.graph.edges[start_coord, end_coord]
            fid = self.__road_links[edge_data['fid']]
            # Concat the road coords to the path coords list
            route_fids.append(fid)
        
        return route_fids
    
