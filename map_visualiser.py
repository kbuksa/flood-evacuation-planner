import rasterio
import rasterio.windows
from rasterio.mask import mask
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import Point as shp_point
from shapely.geometry import mapping
from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar
from matplotlib.patches import Circle, Rectangle
import numpy as np
from point import Point


class MapVisualiser:

    def __init__(self, base_map, elevation_map, shapefile):
        self.__base_map = base_map  # Store the base map
        self.__elevation = elevation_map  # Store the elevation raster
        self.__shapefile = shapefile  # Optional path to shapefile
        self.__loaded_shapefile = None  # Attribute to store loaded shapefile
        self.__point_list = []  # Store markers on the map
        self.__route_line = None  # Store the route from point to desired place
        self.__buffer_radius = 5000  # the elevation raster buffer 5x5 km^2
        self.__all_polygons = []  # Store all polygons from shapefile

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

        # Add each polygon geometry record into list
        for polygon in shape_data.geometry:
            self.__all_polygons.append(polygon)

        return shape_data

    def x_intercept(self, point_y, px1, py1, px2, py2):
        """Calculate the x intercept for ray casting algorithm"""
        # calculation for the x intercept
        return ((point_y - py1) / (py2 - py1)) * (px2 - px1) + px1

    def rey_casting_algorithm(self, point_x, point_y, polygon):
        """Ray casting algorithm to determine if point is inside polygon"""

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
        """Handle ray casting for polygons or multipolygons"""

        # Cycle through all records in list
        for polygon in self.__all_polygons:
            # Check if the polygon is a MultiPolygon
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
        """Checks if point is within the shapefile boundaries"""
        if not self.__all_polygons:
            self.__loaded_shapefile = self.load_shapefile()
        return self.polygon_handling(point.get_x(), point.get_y())

    def add_point_to_list(self, point):
        """Add Point to points list"""
        self.__point_list.append(point)

    def set_route(self, route, graph):
        """Add route to connect the user and highest points"""
        route_coords = []
        for node in route:
            coords = graph.nodes[node]['coords']
            route_coords.append(coords)
        self.__route_line = route_coords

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


    def highest_point_in_radius(self):
        """
        Identifies the highest point within a 5 km radius of user's location.
        This will use the elevation data and calculate the highest point within the buffer.
        """
        # Create a circular buffer geometry using Shaply
        user_point = shp_point(self.__point_list[0].get_x(), 
                               self.__point_list[0].get_y())
        buffer_radius = user_point.buffer(self.__buffer_radius)
        
        with rasterio.open(self.__elevation) as src:
            # Mask the raster with the circular geometry
            masked_elev, transform = mask(src, 
                                                [mapping(buffer_radius)], 
                                                crop=True)
            masked_elev = masked_elev[0]
        
        # Find the highest point in buffer & get its indices
        highest_elevation = np.max(masked_elev)
        row, col = np.unravel_index(np.argmax(masked_elev), 
                                            masked_elev.shape)
        
        # Convert indices to coordinates
        highest_easting, highest_northing = rasterio.transform.xy \
            (transform, row, col)
        highest_point_coords = (round(highest_easting), 
                                round(highest_northing))
        
        return highest_elevation, highest_point_coords

    def alternative_highest_point_in_radius(self):
        """
        Identifies the 95% highest point within a 5 km radius 
        of the user's location as an alternative.

        This will use the elevation data and calculate the 
        highest point within the buffer.
        """
        # Create a circular buffer geometry using Shaply
        user_point = shp_point(self.__point_list[0].get_x(), 
                               self.__point_list[0].get_y())
        buffer_radius = user_point.buffer(self.__buffer_radius)
        
        with rasterio.open(self.__elevation) as src:
            # Mask the raster with the circular geometry
            masked_elev, transform = mask(src, 
                                                [mapping(buffer_radius)], 
                                                crop=True)
            masked_elev = masked_elev[0]
        
        # Find the highest point in buffer
        highest_elevation = np.max(masked_elev)

        # 95th percentile height
        target_elevation = highest_elevation * 0.95
        
        # Find the closest alt highest point in buffer & get its indices
        alt_elev = np.ma.masked_greater(masked_elev, target_elevation)
        closest_elevation = np.ma.max(masked_elev)
        row, col = np.unravel_index(np.ma.argmax(alt_elev), 
                                    masked_elev.shape)
        
        # Convert indices to coordinates
        highest_easting, highest_northing = rasterio.transform.xy \
            (transform, row, col)
        highest_point_coords = (round(highest_easting), 
                                round(highest_northing))
        
        return closest_elevation, highest_point_coords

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

        # Plot setup 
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
        
        # Plot route if it exists
        if self.__route_line:
            route_coords = np.array(self.__route_line)
            ax.plot(route_coords[:, 0], route_coords[:, 1], 
                    color='blue', label='Shortest Route')

        # Plot all markers in self.__point_list as red points
        colors = plt.cm.viridis(np.linspace(0, 1, len(self.__point_list)))

        for i, point in enumerate(self.__point_list):
            ax.plot(point.get_x(), point.get_y(),
                    'o', label=point.get_label(), color=colors[i])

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
        
        # scale_length_km = 10  # 5km scale bar (adjust as necessary)
        # scale_length_pixels = 0.15  # Length in pixels on plot

        # # Calculate the pixel-to-km ratio
        # x_scale_ratio = (max_x - min_x) / scale_length_km
        # scale_bar_pixels = scale_length_km * x_scale_ratio

        # # Choose the position of the scale bar:
        # # Bottom-left corner: (0.05, 0.05)
        # # Bottom-right corner: (0.95, 0.05)
        # scale_bar_position = (0.95, 0.05)

        # # Create the scale bar
        # ax.add_patch(Rectangle(scale_bar_position, 
        #                        scale_bar_pixels / max_x, 0.01, 
        #                        transform=ax.transAxes, color='black'))

        # # Add scale label
        # ax.text(scale_bar_position[0] + 0.02, scale_bar_position[1] + 0.01, 
        #         f'{scale_length_km} km', transform=ax.transAxes,
        #         fontsize=12, color='black', ha='left')

        scalebar = AnchoredSizeBar(ax.transData,
                           2000, '10 km', 'lower right', 
                           pad=0.8,
                           color='black',
                           frameon=True,
                           size_vertical=15)

        ax.add_artist(scalebar)

        # Show the plot
        plt.legend()
        plt.show()

