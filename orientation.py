from point import Point

def input_location(point_name):
    """
    Prompt the user to input Easting and Northing coordinates. 
    """
    print(f'Input for point {point_name}: ')

    easting = float(input('Enter Easting Coordinate: '))
    northing = float(input('Enter Northing Coordinate: '))
    return Point(easting, northing)

def orientation (p, q, r):
    """
    Determine the orientation of three points.

    The parameters being p,q, and r as the points to determine orientation.
    Returns 1 if clockwise, 2 if counterclockwise, 0 if colinear.
    """
    val = (q.get_y() - p.get_y()) * (r.get_x() - q.get_x()) 
    - (q.get_x() - p.get_x()) * (r.get_y() - q.get_y())
    
    if val > 0:
        return 1 #clockwise turn
    elif val < 0:
        return 2 #anticlockwise turn
    else:
        return 0 #colinear

#input coordinates for points
p = input_location('p')
q = input_location('q')
r = input_location('r')

#determining orientation of points p,q, and r
n = orientation (p, q, r)

if n == 1:
    print('Sequence is in clockwise turn') 
elif n == 2:
    print('Sequence is in anticlockwise turn') 
else:
    print('Points are colinear')