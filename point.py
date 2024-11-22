class Point:
    """
    Represents a 2D point

    Attributes:
        __x (float): x-coordinate of point
        __y (float): y-coordinate of point
    """

    def __init__(self, x, y):
        """Initialises the x and y coordinates of point"""
        self.__x = x
        self.__y = y

    def __repr__(self):
        """Returns the Point (x, y) in string type."""
        return f"({self.__x}, {self.__y})"

    def get_x(self):
        """Gets the x value of Point"""
        return self.__x

    def get_y(self):
        """Gets the y value of Point"""
        return self.__y

    def is_in_boundary(self, boundary_min, boundary_max):
        """
        Check if point within the boundaries given

        Arguments:
            boundary_min (tuple): The min (x, y) coordinates.
            boundary_max (tuple): The max (x, y) coordinates.

        Returns:
            in_box (bool): True if Point within boundary, False otherwise
        """
        in_box = False  # Bool variable used for return in function
        # Check if the entered coords are within the boundaries
        if (boundary_min[0] <= self.__x <= boundary_max[0] and 
            boundary_min[1] <= self.__y <= boundary_max[1]):
            # Set boundary check as True (in boundary)
            in_box = True
        return in_box

    # def distance_to(self, other):
    #     return ((self.get_x() - other.get_x()) ** 2 + (self.get_y() - other.get_y()) **2) ** 0.5