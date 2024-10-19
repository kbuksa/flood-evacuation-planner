# Import functions
from point import Point
from user_interface import UserInterface

def main():
    """
    Main function of program to utilise class methods and attributes.

    Current features implemented:
    Task 1: Take coordinate input, check if it is within described 
    boundary, output outcome of if coordinates within boundary.

    Task 3: Utilises classes created for various features of system.
    Current classes being - Point, UserInterface.
    """

    # Boundary box coordinates
    BOUNDARY_MIN = (430000, 80000) # Lower left box boundary check
    BOUNDARY_MAX = (465000, 95000) # Upper right box boundary check

    # Initialise UserInterface Class
    program_ui = UserInterface()

    # Store user location
    user_location = program_ui.input_location()

    # Conditions run only if user entered a location
    if user_location:
        # Run bool function to check if point is in boundary
        point_check = user_location.is_in_boundary(BOUNDARY_MIN, BOUNDARY_MAX)

        # Display outcome if coordinates are in/out the boundary
        program_ui.boundary_check_display(user_location, point_check)


if __name__ == "__main__":
    main()