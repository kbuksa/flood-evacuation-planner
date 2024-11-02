import rasterio
import rasterio.windows
import geopandas as gpd

class MapVisualiser:

    def __init__(self, base_map, elevation_map, shapefile):
        self.__base_map = base_map # Store the base map
        self.__elevation = elevation_map # Store the elevation raster
        self.__shapefile = shapefile    # Optional path to shapefile
        self.__point_list = [] # Store markers on the map
        self.__route_line = None # Store the route from point to desired place
    


    def load_base_map(self):
        """
        Takes the path to the map file and loads it
        
        Following good practice to use `with` to open and handle files
        as taught in lecture, while utilising `rasterio.open()` function
        to customise the approach.
        """
        with rasterio.open(self.__base_map) as src:
            print("CRS of tiff base map is: ", src.crs)
            transform = src.transform
            print("Transform from TIFF (should reflect .tfw if read):",
                   transform)          
            load_map = src.read(1)
            print("basemap bounds: ", src.bounds)
            base_map_extent = src.bounds  # Get the map extent bounds
            return load_map, base_map_extent
        

    def load_elevation_raster(self):
        """
        Takes path to the elevation raster and loads it
        
        Following good practice to use `with` to open and handle files
        as taught in lecture, while utilising `rasterio.open()` function
        to customise the approach.
        """
        with rasterio.open(self.__elevation) as src:
            print("CRS of elevation raster is: ", src.crs)
            load_elevation = src.read(1)
            print("elevation bounds: ", src.bounds)
            elevation_raster_extent = src.bounds  # Get the map extent bounds
            return load_elevation, elevation_raster_extent
        
        
    def load_shapefile(self):
        """
        Load the shapefile as a GeoDataFrame to get its 
        datapoints and connection lines
        """
        shape_data = gpd.read_file(self.__shapefile)
        print("CRS of shapefile:", shape_data.crs)
        return shape_data
    

    def add_point_to_list(self, point):
        """Add Point to points list"""
        self.__point_list.append(point)

    
    def set_route(self, route):
        """Set route attribute to Polyline"""
        self.__route_line = route
