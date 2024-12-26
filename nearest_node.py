import numpy as np
from identify_highest_point import HighestPoint
from rtree import index
from map_visualiser import MapVisualiser
from point import Point
import geopandas as gpd
import rasterio

class NearestNode():
    def __init__(self, elevation_file, shapefile_path):
        self.elevation_file = elevation_file  # Store the elevation file as an instance attribute
        self.shapefile_path = shapefile_path  # Store the shapefile path
        self.elevation_data = self.load_elevation_data(elevation_file)
        self.__point_list = []  # Initialize the point list here
        self.elevation_raster = None
        self.elevation_bounds = None
        self.node_gdf = self.load_node_gdf(shapefile_path)  # Load the nodes GeoDataFrame

    def load_node_gdf(self, shapefile_path):
        """
        Load the nodes GeoDataFrame from the shapefile
        """
        return gpd.read_file(shapefile_path)

    def load_elevation_data(self, elevation_file):
        elevation_data = []
        with open(elevation_file, "r") as file:
            for _ in range(6):
                file.readline()
            for line in file:
                elevation_data.append([float(x) for x in line.split()])
        return np.array(elevation_data)

    def load_elevation_raster(self):
        """
        Loads the elevation raster file using rasterio and returns the elevation data and bounds.
        """
        with rasterio.open(self.elevation_file) as src:  # Now we use self.elevation_file
            self.elevation_raster = src.read(1)  # Read the first band (elevation data)
            self.elevation_bounds = src.bounds  # Get the bounding box of the raster
        return self.elevation_raster, self.elevation_bounds

    def add_point_to_list(self, point):
        """
        Adds a point to the point list for later processing.
        """
        self.__point_list.append(point)

    def find_highest_point_within_radius(self):
        """
        Identifies the highest point within a 5 km radius of the user's location.
        This will use the elevation data and calculate the highest point within the buffer.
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

    def find_nearest_node(self, point):
        """
        Rtree indexing format as taught in lecture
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
        highest_elevation, highest_coords = self.find_highest_point_within_radius()
        if highest_coords:
            nearest_node = self.find_nearest_node(highest_coords)
            return highest_elevation, highest_coords, nearest_node
        return None, None, None

    
#Test with main programme
def main():
    elevation_file = "/Users/azrahusaini/Downloads/Material 2/elevation/SZ.asc"
    base_map_file = "/Users/azrahusaini/Downloads/Material 2/background/raster-50k_2724246.tif"  # Replace with your base map file path
    shapefile_path = "/Users/azrahusaini/Downloads/Material 2/roads/nodes.shp"
    
    map_visualiser = MapVisualiser(base_map_file, elevation_file, shapefile_path)
    
    # Define user location and add it to point list
    user_location = Point("user location", 439619, 85800)  # Replace with actual coordinates
    map_visualiser.add_point_to_list(user_location)
    
    # Create NearestNode instance
    nearest_node = NearestNode(elevation_file, shapefile_path)  # Pass the shapefile path here
    
    # Add the user location to the nearest node instance's point list
    nearest_node.add_point_to_list(user_location)
    
    # Pass the user location or highest point to find the nearest node
    highest_elevation, highest_coords, nearest_node_id = nearest_node.get_highest_elevation_and_nearest_node()
    print(f"Highest Elevation: {highest_elevation}, Coordinates: {highest_coords}, Nearest Node ID: {nearest_node_id}")


if __name__ == "__main__":
    main()
    
    