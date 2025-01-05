from point import Point

"""Module for interacting with the user thorugh input and output commands.

This module provieds methods for taking user inputs for their location
and returning updates on the program's progress and outputting information
about their evacuation.
"""

class UserInterface:
    """A class that handles user inputs and system outputs
    
    This class provides methods for getting user input for locations
    and coordinates, and displaying results of various operations
    and boundary checks.
    """

    def __init__(self):
        """Initialises UserInterface objects.

        No attributes needed to be initialised.
        """
        pass

    def input_location(self):
        """Ask user to input location (Easting & Northing). 

        Returns: 
            Point (object): A Point object representing the input location,
                            coloured red and labelled as 'User Location'
        """
        # Take Easting & Northing inputs
        easting = float(input("Enter Easting Coordinate: "))
        northing = float(input("Enter Northing Coordinate: "))
        # Return Point object created
        return Point(easting, northing, 'User Location', 'red')
    
    def input_triplet_points(self):
        """Prompt User to enter three points (p, q, r) as x, y coordinates.
        
        Returns:
        p, q, r (tuple): Three Point objects (p, q, r) representing 
                        the input coordinates
        """
        print("Enter the coordinates for point p (x, y):")
        p_x = float(input("Enter the x-coordinate of point p: "))
        p_y = float(input("Enter the y-coordinate of point p: "))
        
        print("Enter the coordinates for point q (x, y):")
        q_x = float(input("Enter the x-coordinate of point q: "))
        q_y = float(input("Enter the y-coordinate of point q: "))
        
        print("Enter the coordinates for point r (x, y):")
        r_x = float(input("Enter the x-coordinate of point r: "))
        r_y = float(input("Enter the y-coordinate of point r: "))
        
        # Create Point instances for each of the three points
        p = Point(p_x, p_y)
        q = Point(q_x, q_y)
        r = Point(r_x, r_y)

        # Return the three Point instances
        return p, q, r

    def boundary_check_display(self, point, is_inside_boundary):
        """Displays result of the boundary check for Point object
        
        Args:
        - point (Point object): Point object to be checked
        - is_inside_boundary (bool): Outcome of point boundary check
        """
        if is_inside_boundary:
            print(f"The coordinate {point} is WITHIN the box!")
        else:
            print(f"The coordinate {point} is OUTSIDE the box!")
            print("Entered location is outside set boundary: Program exiting")
            quit()
    
    def within_shapefile_check(self, point, is_inside_shapefile):
        """Displays result of the shapefile boundary check for Point object
        
        Args:
        - point (Point object): Point object to be checked
        - is_inside_shapefile (boolean): outcome of point shapefile 
                                        boundary check
        """
        if is_inside_shapefile:
            print(f"The coordinate {point} is WITHIN Isle of Wight!")
        else:
            print(f"The coordinate {point} is OUTSIDE Isle of Wight!")
            print("Entered location is not on land: Program exiting")
            quit()
    
    def elevation_output(self, elev_type , elevation, coords):
        """Display elevation information for a point.

        Args:
        - elev_type (str): Type of elevation being displayed
        - elevation (float): Elevation value
        - coords (tuple): Coordinates of the point
        """
        if elevation:
            print(f"{elev_type} elevation within 5km: {elevation}m")
            print(f"Coordinates of point: {coords}")
        else:
            print("No valid elevation data found within 5km radius.")