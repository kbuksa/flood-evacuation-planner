class MapVisualiser:

    def __init__(self):
        self.__base_map = None # Attribute to store the base map
        self.__elevation = None # Attribute to store the elevation raster
        self.__point_list = []
        self.__route_line = None # Attribute to store the markers that are in the map
    
    def load_base_map(self, base_map_file):
        """Takes the path to the map file and loads it"""
        pass

    def load_elevation_raster(self, elevation_file):
        """Takes path to the elevation raster and loads it"""
        pass

    def add_point_to_list(self, point):
        """Add Point to points list"""
        self.__point_list.append(point)
    
    def set_route(self, route):
        """Set route attribute to Polyline"""
        self.__route_line = route

    