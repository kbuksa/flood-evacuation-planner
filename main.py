# Import functions
import point as point # Take point class to use to take and store user location

# Setting constants for reusability in the assignment:
# Boundary check constants
# Tuple is formatted as (easting, northing) due to being British National Grid CRS

BOUNDARY_MIN = (430000, 80000) # Lower left box boundary check
BOUNDARY_MAX = (465000, 95000) # Upper right box boundary check

# Function to get user's coordinate entry of where they are
def input_location():
    print( "Please input your current location as a British National Grid coordinate")
    user_location = point.Point(0, 0) # Creates a new Point object which will store the coordinates entered
    user_location.x = float(input("Enter Easting Coordinate: ")) # Store user Easting in the self.x attribute
    user_location.y = float(input("Enter Northing Coordinate: ")) # Store user Northing in the self.y attribute
    return user_location # Return the user_location object with the entered locations


# Function to check if the entered coordinates is within the raster space
def boundary_check(entered_location):
    in_box = False # Bool variable that will dictate the return if you're in/out the boundary

    # Check if the entered coords are within the boundaries
    # Takes the appropriate tuple element for northing/easting
    if (BOUNDARY_MIN[0] <= entered_location.x <= BOUNDARY_MAX[0]) and (BOUNDARY_MIN[1] <= entered_location.y <= BOUNDARY_MAX[1]):
        in_box = True # Set the boundary check as True (within the boundary)
    return in_box # Return the in_box check

def main():
    # Get the user coordinate input from function & store outcome 
    my_location = input_location()
    # Run user coordinates to check if they are within boundary and get the boolean outcome
    coordinate_check = boundary_check(my_location)
    
    # Statement takes the outcome of the boundary check to decide if the coordinates are inside/outside the box
    if coordinate_check:
        # if location_check == TRUE
        print(f"The coordinate ({my_location.x},{my_location.y}) is WITHIN the box!") # Prints the message that entered coordinates are inside the box
    else:
        # if location_check == FALSE
        print(f"The coordinate ({my_location.x},{my_location.y}) is OUTSIDE the box!") # Prints the message that entered coordinates are outside the box


if __name__ == "__main__":
    main()