import geopandas as gpd
from rtree import index

class RoutePlanner:
    """
    Handles the creation of ITN nodes and shortest route calculation
    """

    def __init__(self, node_file, road_file, elevation_map):
        self.node_data = gpd.read_file(node_file)
        self.road_data = gpd.read_file(road_file)
        self.elevation = elevation_map

    def node_index_insertion(self):
        """Create an R-tree spatial index for node searching"""

        idx = index.Index()

        # Iterate over all records in road nodes dataframe
        for n, point in self.node_data.iterrows():
            # Get the x and y coords from geometry column
            x, y = point.geometry.x, point.geometry.y

            # Insert into index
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

        # Grab all the variables of the node
        nearest_node_fid = nearest_node['fid']
        nearest_node_descriptiv = nearest_node['descriptiv']
        nearest_node_geometry = nearest_node['geometry']

        # Separate the x- and y- values to use for plotting
        nearest_node_x = nearest_node_geometry.x
        nearest_node_y = nearest_node_geometry.y
        
        # Returns node coordinates
        return nearest_node_x, nearest_node_y