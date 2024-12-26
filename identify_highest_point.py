import numpy as np
import rasterio
from point import Point


class HighestPoint:
    """
    Class for identifying the highest point within a specified radius
    from a user's location based on elevation data.
    """

    def __init__(self, map_visualiser, user_location):
        self.map_visualiser = map_visualiser
        self.user_location = user_location

    def find_highest_point_within_radius(self):
        """
        Identifies the highest point within a 5 km radius of the user's location.
        This will use the elevation data and calculate the highest point within the buffer.
        """

        # Now call load_elevation_raster with no arguments, since it works with self.__point_list
        # This method doesn't need the user_location passed directly; it uses the first point in __point_list
        load_elevation, elevation_bounds = self.map_visualiser.load_elevation_raster()

        # If there's no elevation data (e.g., the point list is empty), return None
        if load_elevation is None:
            return None, None

        # Find the highest elevation in the buffer
        highest_elevation = np.ma.max(load_elevation)

        # Get the indices (row, col) of the highest elevation
        max_row, max_col = np.unravel_index(np.ma.argmax(load_elevation), load_elevation.shape)

        # Convert row and col to Easting/Northing (geographical coordinates)
        transform_subset = rasterio.transform.from_origin(
            elevation_bounds[0], elevation_bounds[3],
            (elevation_bounds[2] - elevation_bounds[0]) / load_elevation.shape[1],
            (elevation_bounds[3] - elevation_bounds[1]) / load_elevation.shape[0]
        )

        highest_easting, highest_northing = rasterio.transform.xy(transform_subset, max_row, max_col)

        # Round coordinates for cleaner output
        highest_easting = round(highest_easting)
        highest_northing = round(highest_northing)

        return highest_elevation, (highest_easting, highest_northing)
