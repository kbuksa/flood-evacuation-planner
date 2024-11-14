from point import Point #imports point
'''Function to determine the orientation of coordinates p,q, and r'''

def input_location(point_name):
        """
        Ask user for Easting and Northing coordinates. 
        """
        print(f'Input for point {point_name}: ')
         # assigning Easting & Northing coordinates

        easting = float(input('Enter Easting Coordinate: '))
        northing = float(input('Enter Northing Coordinate: '))
        return Point(easting, northing) # Return Point object created

def orientation (p, q, r):
    val = (q.get_y() - p.get_y()) * (r.get_x() - q.get_x()) 
    - (q.get_x() - p.get_x()) * (r.get_y() - q.get_y())
    
    #allocating determinant method given for orientation 
    if val > 0:
        return 1 #putting 1 for clockwise turn
    elif val < 0:
        return 2 #putting 2 for anticlockwise turn
    else:
        return 0 #putting 0 to indicate points are colinear

#allocating values of xy coordinates with Point
p = input_location('p')
q = input_location('q')
r = input_location('r')

#determining orientation of p,q, and r by using condition statements
n = orientation (p, q, r)

if n == 1:
    print('Sequence is in clockwise turn') 
    #prints the entered message that sequence is in clockwise turn
elif n == 2:
    print('Sequence is in anticlockwise turn') 
    #prints the entered message that sequence is in anticlockwise turn
else:
    print('Points are colinear')
    #prints the entered message that points are colinear