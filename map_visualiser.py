import rasterio
import rasterio.windows
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from point import Point

class MapVisualiser:

    def __init__(self, base_map, elevation_map, shapefile):
        self.__base_map = base_map # Store the base map
        self.__elevation = elevation_map # Store the elevation raster
        self.__shapefile = shapefile    # Optional path to shapefile
        self.__point_list = [] # Store markers on the map
        self.__route_line = None # Store the route from point to desired place
        self.__buffer_radius = 5000 # the elevation raster buffer 5x5 km^2
    


    def load_base_map(self):
        """
        Takes the path to the map file and loads it
        
        Following good practice to use `with` to open and handle files
        as taught in lecture, while utilising `rasterio.open()` function
        to customise the approach.
        """
        with rasterio.open(self.__base_map) as src:
            load_map = src.read(1)

            # Get the map extent bounds to use to plot correctly
            base_map_extent = src.bounds 
            return load_map, base_map_extent
        

    def load_elevation_raster(self):
        """
        Takes path to the elevation raster and loads it
        
        Following good practice to use `with` to open and handle files
        as taught in lecture, while utilising `rasterio.open()` function
        to customise the approach.
        """
        # Sets the buffer radius
        buffer_bounds = (
            self.__point_list[0].get_x() - self.__buffer_radius,
            self.__point_list[0].get_y() - self.__buffer_radius,
            self.__point_list[0].get_x() + self.__buffer_radius,
            self.__point_list[0].get_y() + self.__buffer_radius,
        )

        with rasterio.open(self.__elevation) as src:
            # Set elevation raster bounds to 5km x 5km for buffer
            buffer_window = rasterio.windows.from_bounds(
                left=buffer_bounds[0], bottom=buffer_bounds[1], 
                right=buffer_bounds[2], top=buffer_bounds[3], 
                transform=src.transform
            )
            load_elevation = src.read(1, window=buffer_window)

            # Get the raster extent bounds to use to plot correctly
            elevation_raster_extent = buffer_bounds
            return load_elevation, elevation_raster_extent
        
        
    def load_shapefile(self):
        """
        Load the shapefile as a GeoDataFrame to get its 
        datapoints and connection lines
        """
        shape_data = gpd.read_file(self.__shapefile)
        return shape_data
    

    def add_point_to_list(self, point):
        """Add Point to points list"""
        self.__point_list.append(point)

    
    def set_route(self, route):
        """Set route attribute to Polyline"""
        self.__route_line = route
    
    def set_map_boundary(self, user_location):
        """
        Take the user location point and calculate a 20km x 20km
        boundary to display the map with point in centre.
        """
        # Extract the user point to get coordinates
        x_coord = user_location.get_x()
        y_coord = user_location.get_y()

        # Calculate the 20x20 km boundaries
        min_x = x_coord - 10000  # 10 km left
        max_x = x_coord + 10000  # 10 km right
        min_y = y_coord - 10000  # 10 km downward
        max_y = y_coord + 10000  # 10 km upward

        return min_x, max_x, min_y, max_y

    def display_map(self, map_boundary):
        """
        Displays the Matplotlib base map, elevation raster, and
        IoW shapefile layers.

        Sets the map plot to be 20km x 20km using map_boundary

        Adds a colour bar to describe the elevation raster data
        """
        # Extract the boundary tuple to get coord values
        min_x, max_x, min_y, max_y = map_boundary
        
        # Load map's layers
        base_map, base_map_bounds = self.load_base_map()
        elevation_layer, elevation_bounds = self.load_elevation_raster()
        shape_data = self.load_shapefile()

        # Plot setup to plot maps and vectors together on one point
        fig, ax = plt.subplots(figsize=(10, 10))

        # Display the base map
        base_plot = ax.imshow(base_map, cmap='gray', 
                              extent=(base_map_bounds[0], base_map_bounds[2],
                                      base_map_bounds[1], base_map_bounds[3]))
        
        # Create a circle patch for clipping & plots using map coords
        circle = Circle((self.__point_list[0].get_x(), 
                         self.__point_list[0].get_y()),
                         radius=self.__buffer_radius,
                         transform=ax.transData)
        
        # Overlay the elevation raster with transparency
        elev_plot = ax.imshow(elevation_layer, cmap='terrain', alpha=0.6, 
                              extent=(elevation_bounds[0], 
                                      elevation_bounds[2],
                                      elevation_bounds[1], 
                                      elevation_bounds[3]))
        
        # Clips the elevation plot to only show within set circle (mask)
        elev_plot.set_clip_path(circle)
        
        # Overlay the shapefile 
        shape_data.plot(ax=ax, edgecolor="blue", 
                        facecolor="none", linewidth=1)
        
        # Plot all markers in self.__point_list as red points
        for point in self.__point_list:
            ax.plot(point.get_x(), point.get_y(), 'ro')

        # Set plot limits using given boundaries
        ax.set_xlim(min_x, max_x)
        ax.set_ylim(min_y, max_y)
        
        # Add colour bar explaining the elevation levels
        colour_bar = plt.colorbar(elev_plot, ax=ax, orientation='vertical', 
                                  shrink=0.5, pad=0.05)
        colour_bar.set_label('Elevation (m)', rotation=270, labelpad=15)

        # Show the plot
        plt.show()

    def plot_highest_point(self, elevation_data):
        """
        This method will plot the highest point on the map using the elevation data
        and highest point coordinates.
        """
        fig, ax = plt.subplots(figsize=(10, 8))

        # Display the elevation data
        elev_plot = ax.imshow(elevation_data, cmap='terrain', alpha=0.6)
        plt.colorbar(elev_plot, label="Elevation (m)")

        # Add a title and labels
        ax.set_title(f"DEM")
        ax.set_xlabel("Longitude")
        ax.set_ylabel("Latitude")

        # Add a legend
        ax.legend()

        # Show the plot
        plt.show()
