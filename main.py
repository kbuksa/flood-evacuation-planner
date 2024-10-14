def main():
    print("Hello World!")

if __name__ == "__main__":
    main()

x = int(input('Please enter easting value: ')) #Assigning x as float for easting value
y = int(input('Please enter northing value: ')) #Assigning y as float for northing value

if ((424999 < x < 464999) and (74999 < y < 99999)): #if statement in putting the value for easting value (x) and northing value (y) with 'and' to give value range
    print('Point lies inside defined box')

else: #else statement for x and y that does not fall within value range of x and y
    print('Point lies outside defined box, please quit application')