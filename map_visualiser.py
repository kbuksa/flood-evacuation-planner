import rasterio
import rasterio.windows
from rasterio.mask import mask
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import Point as shp_point
from shapely.geometry import mapping
from shapely.geometry import LineString
from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar
from matplotlib.patches import Circle
import numpy as np

"""Map visualisation module for displaying routes and elevation data.

This module handles all map-related tasks including:
- Loading and displaying base map
- Mapanging elevation raster data
- Plotting routes, points and boundaries
- Implementing ray-casting algorithm to check if user point is in polygon
- Creating buffer zones for elevation raster data.

This module also implements cartographic design features:
- north arrow
- scalebar
- legend
- elevation colour bar
"""

class MapVisualiser:
    """Handles map visualisation and geospatial data processing.

    Attributes:
    __elevation (str): Elevation raster file
    unmasked_elevation (np.array): Raw loaded elevation data
    unmasked_transform (list): Transform data for unmasked elevation data
    __masked_elevation (np.array): Masked elevation data
    __masked_transform (list): Transform for masked data
    __base_map (str): Path to base map file
    __shapefile (str): Path to boundary shapefile
    __buffer_radius (int): Radius in metres for analysis
    __point_list (list): List of Point objects to display
    __all_polygons (list): List of shapefile polygons
    __route_fids (list): List of route feature IDs
    """

    def __init__(self, base_map, elevation_map, shapefile):
        # Attributes to store elevation file and loaded elevation data
        self.__elevation = elevation_map
        # Elevation data before masking
        self.unmasked_elevation = None
        self.unmasked_transform = None
        # Elevation data after masking
        self.__masked_elevation = None
        self.__masked_transform = None

        self.__base_map = base_map
        self.__shapefile = shapefile
        self.__buffer_radius = 5000
        self.__point_list = []
        self.__all_polygons = []
        self.__route_fids = []

    def load_base_map(self):
        """Load and process the basemap raster file.

        Opens and reads the basemap tif using rasterio.

        Returns:
        - load_map (np.array): Loaded base map data
        - base_map_extent (tuple): bounds of base map edges.
        """
        with rasterio.open(self.__base_map) as src:
            load_map = src.read(1)

            # Get the map extent bounds to use to plot correctly
            base_map_extent = src.bounds
            return load_map, base_map_extent

    def load_elevation_raster(self):
        """Load and process elevation data within user location buffer.

        Opens and reads the elevation raster using rasterio.
        Loads raster in 10km x 10km window, then masks to a 5km radius
        around user point. Stores masked and unmasked raster data.
        """
        # Sets the buffer to be 10kmx10km
        buffer_bounds = (
            self.__point_list[0].get_x() - self.__buffer_radius*2,
            self.__point_list[0].get_y() - self.__buffer_radius*2,
            self.__point_list[0].get_x() + self.__buffer_radius*2,
            self.__point_list[0].get_y() + self.__buffer_radius*2,
        )

         # Create a circular buffer geometry using Shaply
        user_point = shp_point(self.__point_list[0].get_x(), 
                               self.__point_list[0].get_y())
        buffer_radius = user_point.buffer(self.__buffer_radius)
        
        with rasterio.open(self.__elevation) as elev:
            # Set elevation raster bounds to 10km x 10km for initial buffer
            buffer_window = rasterio.windows.from_bounds(
                left=buffer_bounds[0], bottom=buffer_bounds[1],
                right=buffer_bounds[2], top=buffer_bounds[3],
                transform=elev.transform)
            
            # Read raster data within window bounds
            self.unmasked_elevation = elev.read(1, window=buffer_window)
            self.unmasked_transform = rasterio.windows.transform(buffer_window,
                                                          elev.transform)
            # Mask the raster with the circular buffer of 5km
            # Chat GPT used to figure out how to mask elevation
            # data when loading it using rasterio and shapely
            masked_elev, transform = mask(elev, 
                                          [mapping(buffer_radius)], 
                                          crop=True)
            masked_elev = masked_elev[0]
            
            # Store loaded elevation and transform in attributes
            self.__masked_elevation = masked_elev
            self.__masked_transform = transform

    def load_shapefile(self):
        """Load and process Isle of Wight boundary shapefile

        Reads shapefile using Geopandas and extracts all polygons
        from multipolygon

        Returns:
        shape_data (geopandas.GeoDataFrame): Loaded IoW shapefile data
        """
        shape_data = gpd.read_file(self.__shapefile)

        # Add each polygon geometry record into list
        for polygon in shape_data.geometry:
            self.__all_polygons.append(polygon)

        return shape_data
    
    def add_point_to_list(self, point):
        """Add Point object to visualisation list
        
        Args:
        - point (Point): Point object to be added to list
        """
        self.__point_list.append(point)
        
        # When first point added (user point), load elevation data
        if len(self.__point_list) == 1:
            self.load_elevation_raster()

    def set_route(self, route):
        """Add route to connect the user and highest points
        
        Args:
        - route (list): List of routes to be added to list
        """
        self.__route_fids.append(route)

    def x_intercept(self, point_y, px1, py1, px2, py2):
        """Calculate x intercept for ray casting algorithm.
        
        Args:
        - point_y (float): Y-coordinate of the test point
        - px1 (float): X-coordinate of first polygon point
        - py1 (float): Y-coordinate of first polygon point
        - px2 (float): X-coordinate of second polygon point
        - py2 (float): Y-coordinate of second polygon point

        Returns:
        float: X-coordinate of the intersection point
        """
        # calculation for the x intercept
        return ((point_y - py1) / (py2 - py1)) * (px2 - px1) + px1

    def rey_casting_algorithm(self, point_x, point_y, polygon):
        """Ray casting algorithm to determine if point is inside polygon.
        
        Uses ray-casting algorithm to check if point lies inside a
        polygon by counting intersections between the horizontal ray 
        and the polygon's boundary.

        Args:
        - point_x (float): X-coordinate of test point
        - point_y (float): Y-coordinate of test point
        - polygon (Polygon): Polygon to test against

        Returns:
        boolean: True if point is inside polygon, False otherwise
        """

        # Set count for how many intersections
        intersect_count = 0

        # Get all points of polygon
        polygon_points = list(polygon.exterior.coords)

        # For each point in polygon
        for i in range(len(polygon_points)):
            # Get the (x,y) of current and next point.
            # Coordinates used to make line for intersection check
            # with point ray
            px1, py1 = polygon_points[i]

            # checks if it is at last point to loop back to first point
            if i == (len(polygon_points) - 1):
                px2, py2 = polygon_points[0]
            else:  # If not at last point of coordinates, proceed to next coord
                px2, py2 = polygon_points[i + 1]

            # check if the ray is crossing vertices of polygon
            if (py1 < point_y) != (py2 < point_y):
                # get the x-intersect of ray and polygon line
                x_intersect = self.x_intercept(point_y, px1, py1, px2, py2)

                # check if the intercept is right of point
                if point_x < x_intersect:
                    # Counter incremented
                    intersect_count += 1
        print("count: ", intersect_count)
        # Return boolean of check if odd number of intersections
        return intersect_count % 2 == 1

    def polygon_handling(self, point_x, point_y):
        """Handle ray casting for polygons and multipolygons.

        Runs ray-casting algorithm test on all polygons given.
        
        Args:
        - point_x (float): X-coordinate of test point
        - point_y (float): Y-coordinate of test point

        Returns:
        bool: True if point is within any polygon, False otherwise
        """

        # Cycle through all records in list
        for polygon in self.__all_polygons:
            # Check if the polygon is a MultiPolygon
            # Chat GPT used to identify how to handle multi polygon cases
            if polygon.geom_type == "MultiPolygon":
                # Splits MultiPolygon into respective polygons
                for single_polygon in polygon.geoms:
                    # Handles ray casting algorithm for separate polygon
                    if self.rey_casting_algorithm(point_x, point_y,
                                                  single_polygon):
                        return True
                return False

            # If polygon given is not a MultiPolygon
            return self.rey_casting_algorithm(point_x, point_y, polygon)

    def is_point_in_shapefile(self, point):
        """Checks if point is within the shapefile boundaries.
        
        Args:
        -point (Point): Point object to test

        Returns:
        bool: True if point is within shapefile boundary, False otherwise
        """
        if not self.__all_polygons:
            self.load_shapefile()
        return self.polygon_handling(point.get_x(), point.get_y())

    def set_map_boundary(self, user_location):
        """Calculate map display boundaries centred on user location.

        Creates a 20km x 20km boundary box.

        Args:
        - user_location (Point): User's location point

        Returns:
        tuple: (min_x, max_x, min_y, max_y) defining map boundaries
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


    def highest_point_in_radius(self):
        """Find highest elevation within buffer radius.

        Identifies the highest point within a 5 km radius of user's location.
        This will use the elevation data and calculate 
        the highest point within the buffer.

        Returns:
        - highest_elevation (float): The elevation value at highest point
        - highest_point_coords (tuple): (easting, northing) coordinates 
                                        of highest point
        """
        highest_elevation = np.max(self.__masked_elevation)
        # Chat GPT used to figure out how to get the relative
        # row and column of elevation and convert it to coordinate
        row, col = np.unravel_index(np.argmax(self.__masked_elevation), 
                                            self.__masked_elevation.shape)
        
        # Convert indices to coordinates
        highest_easting, highest_northing = rasterio.transform.xy \
            (self.__masked_transform, row, col)
        highest_point_coords = (highest_easting, 
                                highest_northing)
        
        return highest_elevation, highest_point_coords

    def alternative_highest_point_in_radius(self):
        """Find 95th percentile highest elevation within buffer radius.

        Identifies the 95% highest point within a 5 km radius 
        of the user's location as an alternative.

        Returns:
        - closest_elevation (float): The elevation value at alternative point
        - highest_point_coords (tuple): (easting, northing) coordinates 
                                        of alternative point
        """
        # Find the highest point in buffer
        highest_elevation = np.max(self.__masked_elevation)

        # 95th percentile height
        target_elevation = highest_elevation * 0.95
        
        # Find the closest alt highest point in buffer & get its indices
        # Hide all values larger than the target elevation
        alt_elev = np.ma.masked_greater(self.__masked_elevation, 
                                        target_elevation)
        
        # Get the highest elevation from the remaining elevation
        # Chat GPT used to figure out how to get the relative
        # row and column of elevation and convert it to coordinate
        closest_elevation = np.ma.max(self.__masked_elevation)
        row, col = np.unravel_index(np.ma.argmax(alt_elev), 
                                    self.__masked_elevation.shape)
        
        # Convert indices to coordinates
        highest_easting, highest_northing = rasterio.transform.xy \
            (self.__masked_transform, row, col)
        highest_point_coords = (highest_easting, 
                                highest_northing)
        
        return closest_elevation, highest_point_coords

    def display_map(self, map_boundary):
        """Create and display the final map visualisation.

        Combines all map elements including:
        - Base map
        - Elevation raster
        - Route lines
        - Point markers
        - North arrow
        - Scale bar
        - Legend
        - Elevation colour bar

        Args:
        - map_boundary (tuple): the min and max x- and y- for map extent
        """
        # Extract the boundary tuple to get coord values
        min_x, max_x, min_y, max_y = map_boundary

        # Load map's layers
        base_map, base_map_bounds = self.load_base_map()

        # Plot setup 
        fig, ax = plt.subplots(figsize=(10, 10))

        # Display the base map
        ax.imshow(base_map, cmap='gray',
                  extent=(base_map_bounds[0], base_map_bounds[2],
                          base_map_bounds[1], base_map_bounds[3]))
        
        # Get the exact bounds of the masked elevation data
        elevation_bounds = rasterio.transform.array_bounds(
            height=self.__masked_elevation.shape[0],
            width=self.__masked_elevation.shape[1],
            transform=self.__masked_transform)

        # Create a circle patch for clipping & plots using map coords
        circle = Circle((self.__point_list[0].get_x(),
                         self.__point_list[0].get_y()),
                        radius=self.__buffer_radius,
                        transform=ax.transData)

        # Overlay the elevation raster with transparency
        elev_plot = ax.imshow(self.__masked_elevation, 
                              cmap='terrain', alpha=0.6,
                              extent=(elevation_bounds[0],
                                      elevation_bounds[2],
                                      elevation_bounds[1],
                                      elevation_bounds[3]))

        # Clips the elevation plot to only show within set circle (mask)
        elev_plot.set_clip_path(circle)

        # Style options to give the 2 routes
        route_styling = [['blue', 'highest point'], 
                         ['magenta', 'alt highest point']]

        for i, route in enumerate(self.__route_fids):
            # Chat GPT used to help in plotting the route using the road links
            # And for setting label only once
            colour, label = route_styling[i]

            for line in route:
                coords = line['coords']
                route_line = LineString(coords)
                x, y = route_line.xy

                # Set label only once
                ax.plot(x, y, color=colour, 
                        label=f'Shortest route:\n{label}' if 
                        f'Shortest route:\n{label}' not in 
                        [line.get_label() for line in ax.lines] else None)

        for point in self.__point_list:
            ax.plot(point.get_x(), point.get_y(),
                    'o', label=point.get_label(), color=point.get_colour())

        # Set plot limits using given boundaries
        ax.set_xlim(min_x, max_x)
        ax.set_ylim(min_y, max_y)

        # Add colour bar explaining the elevation levels
        colour_bar = plt.colorbar(elev_plot, ax=ax, orientation='vertical',
                                  shrink=0.5, pad=0.05)
        colour_bar.set_label('Elevation (m)', rotation=270, labelpad=15)

        # Adding north arrow
        ax.annotate('N', xy=(0.05, 0.95), xytext=(0.05, 0.9-0.05),
            arrowprops=dict(facecolor='black', width=5, headwidth=11),
            ha='center', va='center', fontsize=12,
            xycoords=ax.transAxes)

        # Scalebar created using documentation from Matplotlib documentation
        # https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.axes_grid1.anchored_artists.AnchoredSizeBar.html
        scalebar = AnchoredSizeBar(ax.transData,
                           2000, '2 km', 'lower right', 
                           pad=0.8,
                           color='black',
                           frameon=True,
                           size_vertical=15)

        ax.add_artist(scalebar)

        # Show the plot
        plt.legend()
        plt.show()

