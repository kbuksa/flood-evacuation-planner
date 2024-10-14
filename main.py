import point as point

my_location=point.Point(0,0)
def input_location():
    print( "Please input your current location as a British National Grid coordinate")
    my_location.x = float(input("Easting:"))
    my_location.y = float(input("Northing:"))
    return my_location

def if_in_region(my_location):
    if (430000 <= my_location.x <= 465000) and (80000 <=my_location.y <= 95000) :
        return True
    else:
        return False

def output_location(my_location):
    point_location = if_in_region(my_location)
    if point_location == True:
        print("the point lies inside the defined box")
    else:
        print("You are outside this defined box, please quit the application")

def main():
    my_location = input_location()
    output_location(my_location)

if __name__ == '__main__':
    main()
