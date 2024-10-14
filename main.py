# Setting constants for reusability in the assignment:
# Boundary check constants
# Tuple is formatted as (easting, northing) due to being British National Grid CRS

BOUNDARY_MIN = (430000, 80000) # Lower left box boundary check
BOUNDARY_MAX = (465000, 95000) # Upper right box boundary check

# Function to check if the entered coordinates is within the raster space
# TODO: complete box check to compare that the easting and northing coords entered are within the box
def boundary_check(entry_easting=0, entry_northing=0):
    in_box = False # Bool variable that will dictate the return if you're in/out the boundary

    # Check if the entered coords are within the boundaries
    # Takes the appropriate tuple element for northing/easting
    if (BOUNDARY_MIN[0] <= entry_easting <= BOUNDARY_MAX[0]) and (BOUNDARY_MIN[1] <= entry_northing <= BOUNDARY_MAX[1]):
        in_box = True # Set the boundary check as True (within the boundary)
    
    return in_box # Return the in_box check

# Main function
# TODO: complete input of coordinates and output of the boundary check function
def main():
    entry_easting = float(input("Enter your Easting coordinate: ")) # Take user entry for their Easting
    entry_northing = float(input("Enter your Northing coordinate: ")) # Take user entry for their Northing

    # Variable to store the outcome of the boundary check based on user input
    location_check = boundary_check(entry_easting, entry_northing)

    # Statement takes the outcome of the boundary check to decide if the coordinates are inside/outside the box
    if location_check:
        # if location_check == TRUE
        print(f"The coordinate ({entry_easting},{entry_northing}) is WITHIN the box!") # Prints the message that entered coordinates are inside the box
    else:
        # if location_check == FALSE
        print(f"The coordinate ({entry_easting},{entry_northing}) is OUTSIDE the box!") # Prints the message that entered coordinates are outside the box


if __name__ == "__main__":
    main()