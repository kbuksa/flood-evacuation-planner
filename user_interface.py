# Imports
from point import Point # Importing Point class to create points from user input


class UserInterface:

    def __init__(self):
        # Empty initialiser as no variables need to be stored
        pass

    def input_location(self):
        """Ask user to input current location (Easting & Northing) and returns a Point object."""
        easting = float(input("Enter Easting Coordinate: ")) # Take Easting from user input
        northing = float(input("Enter Northing Coordinate: ")) # Take Northing from user input
        return Point(easting, northing) # Return Point object with the user entered coordinates

    def boundary_check_display(self, point, is_inside_boundary):
        """Displays result of the boundary check for Point object"""
        if is_inside_boundary:
            # if location_check == TRUE
            print(f"The coordinate ({point.get_x()},{point.get_y()}) is WITHIN the box!") # Prints the message that entered coordinates are inside the box
        else:
            # if location_check == FALSE
            print(f"The coordinate ({point.get_x()},{point.get_y()}) is OUTSIDE the box!") 