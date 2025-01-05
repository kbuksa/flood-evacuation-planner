from point import Point
from user_interface import UserInterface
from orientation_checker import OrientationChecker
from map_visualiser import MapVisualiser
from route_planner import RoutePlanner

"""Main program module for Isle of Wight emergency route planning system.

This module uses various components from other supporting files to
help users find the safest routes to high ground during a potential
flooding. This program handles:
- User location input and validation
- Elevation and terrain analysis
- Route planning to nearest high ground
- Map visualisation

The program implements solutions to Tasks 1-8, with additional 
features:
- Point-In-Polygon (PiP) (ray-casting algorithm) check
- Alternative highest point for additional options and routing.

Use:
Run this file to start the program, enter this in the terminal
once you are within the project's working directory:
python main.py
"""

def main():
    """
    Main function of program to utilise class methods and attributes.

    Current features implemented:
    Task 1: Take coordinate input, check if it is within described 
    boundary, output outcome of if coordinates within boundary.

    Task 2: Take p,q, and r (triplet points) coordinate input, 
    output outcome of orientation.

    Task 3: Utilises classes created for various features of system.
    Current classes being - Point, UserInterface, OrientationChecker.

    Task 5: Loading the base map, elevation raster and shapefile onto
    a plot, overlaying one another correctly

    Task 6: Loads elevation raster to be in a 5km buffer around point,
    identifies the highest point within that buffer.

    Task 7: Loads road node data and indexes using R-tree, then finds
    nearest ITN nodes from user point and highest point

    Task 8: Loads ITN json file and creates a NetworkX graph tree.
    Graph tree used to conduct shortest path algorithm from
    user point to highest point nodes.

    The program will exit if the user's location is:
    - Outside the boundary box (430000, 80000) to (465000, 95000)
    - Outside the Isle of Wight shapefile boundary
    """
    # File paths for base map, elevation, and shapefile
    map_file = "Material/background/raster-50k_2724246.tif"
    elevation_file = "Material/elevation/SZ.asc"
    shapefile_iow = "./Material/shape/isle_of_wight.shp"
    node_shapefile = "./Material/roads/nodes.shp"
    json_file = "Material/itn/solent_itn.json"

    # Boundary box coordinates
    BOUNDARY_MIN = (430000, 80000)  # Lower left box boundary check
    BOUNDARY_MAX = (465000, 95000)  # Upper right box boundary check

    # Initialise classes
    program_ui = UserInterface()
    orientation_checker = OrientationChecker()
    map_visualiser = MapVisualiser(map_file, elevation_file, shapefile_iow)

    # Store user location
    user_location = program_ui.input_location()

    # Conditions run only if user entered a location
    if user_location:
        # Run bool function to check if point is in boundary
        point_check = user_location.is_in_boundary(BOUNDARY_MIN, BOUNDARY_MAX)

        # Display outcome if coordinates are in/out the boundary
        program_ui.boundary_check_display(user_location, point_check)

        # Display outcome if coordinates are in/out of isle boundaries
        shapefile_check = map_visualiser.is_point_in_shapefile(user_location)
        program_ui.within_shapefile_check(user_location, shapefile_check)

        # Get the triplet points (p, q, r) from user via the UI
        # p, q, r = program_ui.input_triplet_points()
        #
        # # Obtain the orientation result
        # orientation_result = orientation_checker.orientation_type(p, q, r)
        #
        # # Prints the orientation result based on the input points
        # print(f"The points p, q, and r form a {orientation_result} turn.")

        # Storing Point objects and displaying map
        map_visualiser.add_point_to_list(user_location)

        # Find the highest point within a specified radius
        highest_elev, highest_coords = map_visualiser.highest_point_in_radius()
        elev_rounded = round(highest_elev)

        # Return highest point information
        program_ui.elevation_output("Highest", 
                                    elev_rounded, highest_coords)

        highest_point = Point(highest_coords[0], highest_coords[1],
                              f'highest_point: {elev_rounded}m', 
                              'darkblue')
        # Storing highest_point Point objects
        map_visualiser.add_point_to_list(highest_point)

        # Find the 95% highest point within a specified radius
        # the procedure is similar to that of finding the highest point
        alt_highest_elev, alt_highest_coords = \
            map_visualiser.alternative_highest_point_in_radius()
        alt_elev_rounded = round(alt_highest_elev)
        # Return alt highest point information
        program_ui.elevation_output("95% Highest", 
                                    alt_elev_rounded, alt_highest_coords)

        second_highest_point = Point(alt_highest_coords[0], 
                                     alt_highest_coords[1], 
                                     f'alt highest point: {alt_elev_rounded}m',
                                     'gold')
        # Storing highest_point Point objects
        map_visualiser.add_point_to_list(second_highest_point)

        unmasked_elev_data = (map_visualiser.unmasked_elevation, 
                              map_visualiser.unmasked_transform)

        route_planner = RoutePlanner(node_shapefile, unmasked_elev_data, 
                                     json_file)

        # ITN node identification
        start_node_fid, start_node = \
            route_planner.nearest_node_to_point(user_location)
        end_node_fid, end_node = \
            route_planner.nearest_node_to_point(highest_point)
        alt_end_node_fid, alt_end_node = \
            route_planner.nearest_node_to_point(second_highest_point)

        # Adding node points to list for plotting
        start_node_point = Point(start_node[0], start_node[1],
                                 'start node', 'orange')
        map_visualiser.add_point_to_list(start_node_point)
        end_node_point = Point(end_node[0], end_node[1],
                               'end node', 'purple')
        map_visualiser.add_point_to_list(end_node_point)
        alt_end_node_point = Point(alt_end_node[0], alt_end_node[1],
                                   None, 'purple')
        map_visualiser.add_point_to_list(alt_end_node_point)

        # Find shortest path from user node to highest point node
        route_result = route_planner.get_route(start_node_fid, end_node_fid)

        # Find shortest path from user node to alt highest point node
        alt_route_result = route_planner.get_route(start_node_fid, 
                                                   alt_end_node_fid)

        if route_result:
            # Add route to map
            map_visualiser.set_route(route_result)
            map_visualiser.set_route(alt_route_result)

        # Visualise map
        map_boundaries = map_visualiser.set_map_boundary(user_location)
        map_visualiser.display_map(map_boundaries)


if __name__ == "__main__":
    main()
