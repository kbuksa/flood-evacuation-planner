#input their current location as a British National Grid coordinate (easting and northing)
import array as arr
def input_location():
    print( "Please input your current location as a British National Grid coordinate")
    location = arr.array("d",[float(input("Easting:")),float(input("Northing:"))])
    return location

# whether the user is within a box (430000, 80000) and (465000, 95000)
def if_in_region(location):
    easting = location[0]
    northing = float(location[1])
    if easting >= 430000 and easting <= 465000 and northing <= 95000 and northing >= 80000:
        return True
    else:
        return False

#As output, the application should return whether the point lies inside or outside the defined box.
def output_location(location):
    point_location = if_in_region(location)
    if point_location == True:
        print("the point lies inside the defined box")
    else:
        print("You are outside this defined box, please quit the application")

def main():
    location = input_location()
    output_location(location)

if __name__ == '__main__':
    main()
