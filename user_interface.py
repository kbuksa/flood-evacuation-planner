# Imports
from point import Point


class UserInterface:
    """Handles user inputs and system outputs"""

    def __init__(self):
        """
        Initialises UserInterface objects.
        Currently no attributes needed to be initialised.
        """
        pass

    def input_location(self):
        """
        Ask user to input location (Easting & Northing). 

        Returns: 
            Point(easting, northing) (object).
        """
        # Take Easting & Northing inputs
        easting = float(input("Enter Easting Coordinate: "))
        northing = float(input("Enter Northing Coordinate: "))
        return Point("User Location", easting, northing) # Return Point object created

    def boundary_check_display(self, point, is_inside_boundary):
        """
        Displays result of the boundary check for Point object
        
        Arguments:
            point (Point object): Point object to be checked
            is_inside_boundary (bool): outcome of point boundary check
        """
        if is_inside_boundary:
            print(f"The coordinate {point} is WITHIN the box!")
        else:
            print(f"The coordinate {point} is OUTSIDE the box!")
    
    def within_shapefile_check(self, point, is_inside_shapefile):
        """
        Displays result of the shapefile boundary check for Point object
        
        Arguments:
            point (Point object): Point object to be checked
            is_inside_shapefile (bool): outcome of point shapefile 
            boundary check
        """
        if is_inside_shapefile:
            print(f"The coordinate {point} is WITHIN Isle of Wight!")
        else:
            print(f"The coordinate {point} is OUTSIDE Isle of Wight!")