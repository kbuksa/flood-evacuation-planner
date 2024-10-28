from map_visualiser import MapVisualiser
import rasterio
from rasterio import plot

def main():
    # Variables storing paths to base map and elevation raster
    map_file = "./Material/background/raster-50k_2724246.tif"
    elevation_file = "./Material/elevation/SZ.asc"

    # Create new map object to store maps
    new_map = MapVisualiser(map_file, elevation_file)

    # Load the base map and elevation rasters
    base_map = new_map.load_base_map()
    elevation_layer = new_map.load_elevation_raster()


    rasterio.plot.show(base_map)
    rasterio.plot.show(elevation_layer)


if __name__ == "__main__":
    main()
