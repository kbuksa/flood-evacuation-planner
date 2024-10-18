class Point:
    def __init__(self, x, y):
        # Set private variables of easting and northing
        self.__x = x
        self.__y = y

    def __repr__(self):
        return f"({self.x}, {self.y})"

    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    # Check if the entered coordinates is in the defined box
    def is_in_boundary(self, boundary_min, boundary_max):
        in_box = False  # Bool variable that will dictate the return if you're in/out the boundary
        # Check if the entered coords are within the boundaries
        # Takes the appropriate tuple element for northing/easting
        if (boundary_min[0] <= self.__x <= boundary_max[0]) and (
                boundary_min[1] <= self.__y <= boundary_max[1]):
            in_box = True  # Set the boundary check as True (within the boundary)
        return in_box  # Return the in_box check