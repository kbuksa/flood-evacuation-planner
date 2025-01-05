import numpy as np
from identify_highest_point import HighestPoint
from rtree import index
from map_visualiser import MapVisualiser
from point import Point
import geopandas as gpd
import rasterio

class NearestNode():
    def __init__(self, elevation_file, road_shapefile):
        self.elevation_file = elevation_file  # Store the elevation file as an instance attribute
        self.road_shapefile = road_shapefile  # Store the shapefile path
        self.elevation_data = self.load_elevation_data(elevation_file)
        self.__point_list = []  # Initialize the point list here
        self.elevation_raster = None
        self.elevation_bounds = None
        self.node_gdf = self.load_node_gdf(road_shapefile)  
        # Nodes are loaded via GeoDataFrame

    def load_node_gdf(self, road_shapefile):
        """
        Load the nodes GeoDataFrame from the shapefile.

        Returns loaded GeoDataFrame of road nodes
        """
        return gpd.read_file(road_shapefile)

    def load_elevation_data(self, elevation_file):
        """
        Load elevation data from ASCII file to be returned into a NumPy array.
        """
        elevation_data = []
        with open(elevation_file, "r") as file:
            for _ in range(6):
                file.readline()
            for line in file:
                elevation_data.append([float(x) for x in line.split()])
        return np.array(elevation_data)

    def load_elevation_raster(self):
        """
        Loads the elevation raster file using rasterio. 
        Returns the elevation data and bounds.
        """
        with rasterio.open(self.elevation_file) as src:
            self.elevation_raster = src.read(1)  # Read the first band (elevation data)
            self.elevation_bounds = src.bounds  # Get the bounding box of the raster
        return self.elevation_raster, self.elevation_bounds
    # ChatGPT utilised in debugging in lines 37-45

    def add_point_to_list(self, point):
        """
        Adds a point to the internal point.
        """
        self.__point_list.append(point)

    def find_highest_point_within_radius(self):
        """
        Identifies the highest point within a 5 km radius of the user's location.
        This will use the elevation data and calculate the highest point within
        the buffer.

        Returns a tuple of the highest elevation value and coordinates of the
        point (Easting, Northing).
        """
        if not self.__point_list:
            return None, None  # Return None if no points have been added

        # Call load_elevation_raster to load the raster data and bounds
        load_elevation, elevation_bounds = self.load_elevation_raster()

        if load_elevation is None:
            return None, None

        highest_elevation = np.ma.max(load_elevation)

        max_row, max_col = np.unravel_index(np.ma.argmax(load_elevation), load_elevation.shape)

        transform_subset = rasterio.transform.from_origin(
            elevation_bounds[0], elevation_bounds[3],
            (elevation_bounds[2] - elevation_bounds[0]) / load_elevation.shape[1],
            (elevation_bounds[3] - elevation_bounds[1]) / load_elevation.shape[0]
        )

        highest_easting, highest_northing = rasterio.transform.xy(transform_subset, max_row, max_col)

        highest_easting = round(highest_easting)
        highest_northing = round(highest_northing)

        return highest_elevation, (highest_easting, highest_northing)
    # Using the function from the main branch (finding the highest point from 
    # Task 6) to assist in finding the highest point to then find the nearest node

    def find_nearest_node(self, point):
        """
        Find the nearest road node to a given point using R-tree indexing.

        Returns integer of the ID of the nearest node.
        """
        if not hasattr(self, 'spatial_index'):
            self.spatial_index = index.Index()
            for idx, row in self.node_gdf.iterrows():
                geom = row.geometry
                x, y = geom.x, geom.y
                self.spatial_index.insert(idx, (x, y, x, y))

        nearest_idx = list(self.spatial_index.nearest((point[0], point[1], point[0], point[1]), 1))[0]

        return self.node_gdf.iloc[nearest_idx]['fid']

    def get_highest_elevation_and_nearest_node(self):
        """
        Get the highest elevation and its nearest node.

        Returns a tuple of the highest elevation, coordinates of the point,
        and nearest ID.
        """
        highest_elevation, highest_coords = self.find_highest_point_within_radius()
        if highest_coords:
            nearest_node = self.find_nearest_node(highest_coords)
            return highest_elevation, highest_coords, nearest_node
        return None, None, None
    # ChatGPT utilised in debugging assistance in lines 98-104

    
#Test with main programme
def main():
    elevation_file = "/Users/azrahusaini/Downloads/Material 2/elevation/SZ.asc"
    base_map_file = "/Users/azrahusaini/Downloads/Material 2/background/raster-50k_2724246.tif"
    road_shapefile = "/Users/azrahusaini/Downloads/Material 2/roads/nodes.shp"
    
    map_visualiser = MapVisualiser(base_map_file, elevation_file, road_shapefile)
    
    # Define user location and add it to point list
    user_location = Point("user location", 439619, 85800)
    map_visualiser.add_point_to_list(user_location)
    
    # Create NearestNode instance
    nearest_node = NearestNode(elevation_file, road_shapefile) 
    
    # Add the user location to the nearest node instance's point list
    nearest_node.add_point_to_list(user_location)
    
    # Pass the user location or highest point to find the nearest node
    highest_elevation, highest_coords, nearest_node_id = nearest_node.get_highest_elevation_and_nearest_node()
    print(f"Highest Elevation: {highest_elevation}, Coordinates: {highest_coords}, Nearest Node ID: {nearest_node_id}")


if __name__ == "__main__":
    main()
    
    