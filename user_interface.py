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
        # Return Point object created
        return Point(easting, northing, 'User Location', 'red')
    
    def input_triplet_points(self):
        """
        User to enter three points (p, q, r) as x, y coordinates.
        Returns the points as Point objects.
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