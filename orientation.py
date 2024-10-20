from point import Point
#writing function to determine the orientation of p,q, and r
def orientation (p, q, r):
    val = (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y) #allocating determinant method given for orientation 
    if val > 0:
        return 1 #putting 1 for clockwise turn
    elif val < 0:
        return 2 #putting 2 for anticlockwise turn
    else:
        return 0 #putting 0 to indicate points are colinear

#allocating values of xy coordinates as given in the example for p, q, and r with Point
p = Point(0,0)
q = Point(4,4)
r = Point(1,2)

#determining orientation of p,q, and r by using condition statements
n = orientation (p, q, r)
if n == 1:
    print('Sequence is in clockwise turn') #prints the entered message that sequence is in clockwise turn
elif n == 2:
    print('Sequence is in anticlockwise turn') #prints the entered message that sequence is in anticlockwise turn
else:
    print('Points are colinear') #prints the entered message that points are colinear

class OrientationChecker: 
    def orientation (p, q, r):
        '''Creating a class to check the triplet orientation.''' #adding docstring for Task 3
        val = (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y) #allocating determinant method given for orientation 
        if val > 0:
            return 1 #putting 1 for clockwise turn
        elif val < 0:
            return 2 #putting 2 for anticlockwise turn
        else:
            return 0 #putting 0 to indicate points are colinear