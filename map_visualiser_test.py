from map_visualiser import MapVisualiser
import matplotlib.pyplot as plt



def main():
    # Boundary box coordinates
    BOUNDARY_MIN = (425000, 75000) # Lower left box boundary check
    BOUNDARY_MAX = (470000, 100000) # Upper right box boundary check

    # Variables storing paths to base map and elevation raster
    map_file = "./Material/background/raster-50k_2724246.tif"
    elevation_file = "./Material/elevation/SZ.asc"
    shapefile_iow = "./Material/shape/isle_of_wight.shp"

    # Create new map object to store maps
    new_map = MapVisualiser(map_file, elevation_file, shapefile_iow)

    # Load the base map and elevation rasters + isle shapefile
    base_map, base_map_bounds = new_map.load_base_map()
    elevation_layer, elevation_bounds = new_map.load_elevation_raster()
    shape_data = new_map.load_shapefile()

    # Plot setup to plot maps and vectors together on one point
    fig, ax = plt.subplots(figsize=(10, 10))

    # Display the base map
    """
    base_map_bounds[0]: min x
    base_map_bounds[1]: min y
    base_map_bounds[2]: max x
    base_map_bounds[3]: max y
    """
    base_plot = ax.imshow(base_map, cmap='gray', 
                          extent=(base_map_bounds[0], base_map_bounds[2],
                                  base_map_bounds[1], base_map_bounds[3]))

    # Overlay the elevation raster with transparency
    elev_plot = ax.imshow(elevation_layer, cmap='terrain', alpha=0.6, 
                          extent=(elevation_bounds[0], elevation_bounds[2],
                                  elevation_bounds[1], elevation_bounds[3]))
    
    # Add colour bar explaining the elevation levels
    colour_bar = plt.colorbar(elev_plot, ax=ax, orientation='vertical', 
                              shrink=0.5, pad=0.05)
    colour_bar.set_label('Elevation (m)', rotation=270, labelpad=15)

    # Overlay the shapefile 
    shape_data.plot(ax=ax, edgecolor="blue", 
                    facecolor="none", linewidth=1)
    
    # Show the plot
    plt.show()

if __name__ == "__main__":
    main()
