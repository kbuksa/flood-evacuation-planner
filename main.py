def main():
    print("Hello World!")

if __name__ == "__main__":
    main()


x = float(input('Please enter easting value: ')) #Assigning x as float for easting value
y = float(input('Please enter northing value: ')) #Assigning y as float for northing value

if ((x > 424999) and (x < 464999)): #if statement in putting the value for easting value (x) with 'and' to give value range
    print('Point lies inside defined box')

if ((y > 74999) and (y < 99999)): #if statement in putting the value for northing value (y) with 'and' to give value range
    print('Point lies inside defined box')

else: #else statement for x and y that does not fall within value range of x and y
    print('Point lies outside defined box, please quit application')