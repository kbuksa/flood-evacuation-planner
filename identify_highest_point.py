import rasterio
import numpy as np
from rasterio.windows import Window
from rasterio.features import geometry_mask
import matplotlib.pyplot as plt
from rasterio.transform import rowcol


class HighestPoint:
    """
    Class for identifying the highest point within a specified radius
    from a user's location based on elevation data.
    """

    def load_elevation_raster(self, elevation_file):
        """
        Loads the elevation raster file and stores it in the object.
        """
        self.__elevation = rasterio.open(elevation_file)
        self.__elevation_transform = self.__elevation.transform
        print(f"Elevation raster loaded from {elevation_file}")

    def create_buffer(self, user_location, radius_km=5):
        """
        Creates a circular buffer of specified radius around the user's location.
        """
        user_point = Point(user_location)
        buffer = user_point.buffer(radius_km * 1000)
        return buffer

    def rasterize_buffer(self, buffer_geom):
        """
        Rasterize the buffer geometry to match the elevation raster's resolution.
        """
        # Create a mask for the raster extent based on buffer geometry
        mask = geometry_mask(
            [buffer_geom],
            out_shape=self.__elevation.shape,
            transform=self.__elevation.transform,
            invert=True  # True for areas inside the buffer
        )
        return mask

    def find_highest_point_within_radius(self, user_location, radius_km=5):
        # Step 1: Calculate user's pixel location in the raster
        user_row, user_col = rowcol(self.__elevation_transform, user_location[0], user_location[1])

        # Step 2: Convert radius to pixels
        pixel_size = self.__elevation.transform[0]

        radius_pixels = int(radius_km * 1000 / pixel_size)

        # Step 3: Create a square window centered at user's pixel location
        # Define window for a 5km x 5km box centered on the user location
        # (col_off,row_off,width,height)

        window = Window(
            user_col - radius_pixels,
            user_row - radius_pixels,
            radius_pixels * 2,
            radius_pixels * 2)

        # Step 4: Read the subset of the raster within the window
        elevation_data = self.__elevation.read(1, window=window)

        transform_subset = self.__elevation.window_transform(window)

        # Step 5: Create a circular buffer around the user's location
        buffer_geom = self.create_buffer(user_location, radius_km=radius_km)

        # Step 6: Rasterize the buffer to create a mask
        buffer_mask = self.rasterize_buffer(buffer_geom)

        # Mask out areas outside the buffer in the subset

        # Convert window attributes to integers for slicing
        row_off = int(window.row_off)
        height = int(window.height)
        col_off = int(window.col_off)
        width = int(window.width)

        # After reading a subset of the raster, make sure the mask is aligned with the window

        mask_subset = buffer_mask[row_off:row_off + height, col_off:col_off + width]

        elevation_data[~mask_subset] = np.nan  # Mask out areas outside the buffer

        # Step 7: Find the highest elevation within the buffer
        highest_elevation = np.nanmax(elevation_data)

        # Get the row and col of the highest point within the buffer
        max_row, max_col = np.unravel_index(np.nanargmax(highest_elevation), elevation_data.shape)

        # Convert row and col to Easting/Northing
        highest_easting, highest_northing = rasterio.transform.xy(
            transform_subset, max_row, max_col
        )

        # Round coordinates for cleaner output
        highest_easting = round(highest_easting)
        highest_northing = round(highest_northing)

        # Plot the clipped raster
        plt.figure(figsize=(10, 8))
        plt.imshow(elevation_data, cmap="terrain", origin="upper", alpha=0.6)
        plt.colorbar(label="Elevation (m)")
        plt.title("Clipped Raster with Buffer")
        plt.xlabel("Column Index")
        plt.ylabel("Row Index")
        plt.show()

        return highest_elevation, (highest_easting, highest_northing)