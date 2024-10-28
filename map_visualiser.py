import rasterio
import rasterio.windows

class MapVisualiser:

    def __init__(self, base_map, elevation_map):
        self.__base_map = base_map # Attribute to store the base map
        self.__elevation = elevation_map # Attribute to store the elevation raster
        self.__point_list = []
        self.__route_line = None # Attribute to store the markers that are in the map

    def load_base_map(self):
        """
        Takes the path to the map file and loads it
        
        Following good practice to use `with` to open and handle files
        as taught in lecture, while utilising `rasterio.open()` function
        to customise the approach.
        """
        with rasterio.open(self.__base_map) as bckground:
            print("CRS of this map is: ", bckground.crs)
            load_map = bckground.read(1)
            return load_map

    def load_elevation_raster(self):
        """
        Takes path to the elevation raster and loads it
        
        Following good practice to use `with` to open and handle files
        as taught in lecture, while utilising `rasterio.open()` function
        to customise the approach.
        """
        with rasterio.open(self.__elevation) as elevation:
            print("CRS of this map is: ", elevation.crs)
            load_elevation = elevation.read(1)
            return load_elevation

    def add_point_to_list(self, point):
        """Add Point to points list"""
        self.__point_list.append(point)
    
    def set_route(self, route):
        """Set route attribute to Polyline"""
        self.__route_line = route
