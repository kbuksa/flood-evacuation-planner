# Import functions
from point import Point
from user_interface import UserInterface
from map_visualiser import MapVisualiser

def main():
    """
    Main function of program to utilise class methods and attributes.

    Current features implemented:
    Task 1: Take coordinate input, check if it is within described 
    boundary, output outcome of if coordinates within boundary.

    Task 3: Utilises classes created for various features of system.
    Current classes being - Point, UserInterface.

    Task 5: Loading the base map, elevation raster and shapefile onto
    a plot, overlaying one another correctly
    """
    # File paths for base map, elevation, and shapefile
    map_file = "./Material/background/raster-50k_2724246.tif"
    elevation_file = "./Material/elevation/SZ.asc"
    shapefile_iow = "./Material/shape/isle_of_wight.shp"

    # Boundary box coordinates
    BOUNDARY_MIN = (430000, 80000) # Lower left box boundary check
    BOUNDARY_MAX = (465000, 95000) # Upper right box boundary check

    # Initialise classes
    program_ui = UserInterface()
    map_visualiser = MapVisualiser(map_file, elevation_file, shapefile_iow)

    # Store user location
    user_location = program_ui.input_location()

    # Conditions run only if user entered a location
    if user_location:
        # Run bool function to check if point is in boundary
        point_check = user_location.is_in_boundary(BOUNDARY_MIN, BOUNDARY_MAX)

        # Display outcome if coordinates are in/out the boundary
        program_ui.boundary_check_display(user_location, point_check)

        if not point_check:
            print("Entered location is outside set boundary: Program exiting")
            quit()
        
        # Display outcome if coordinates are in/out of isle boundaries
        shapefile_check = map_visualiser.is_point_in_shapefile(user_location)
        program_ui.within_shapefile_check(user_location, shapefile_check)

        if not shapefile_check:
            print("Entered location is not on land: Program exiting")
            quit()

        # Storing Point objects and displaying map
        map_visualiser.add_point_to_list(user_location)
        map_boundaries = map_visualiser.set_map_boundary(user_location)
        map_visualiser.display_map(map_boundaries)

if __name__ == "__main__":
    main()