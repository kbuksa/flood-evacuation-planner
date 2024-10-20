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

#creating function to determine the orientation of an ordered triplet of points
class Point: #using class Point to assign xy coordinates for points p,q and r
    def __init__(self, x, y):
        self.x = x
        self.y = y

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
    print('Points are collinear') #prints the entered message that points are colinear

# test orientation.py
from point import Point
from orientation import OrientationChecker
def run_tests():
    # Test for collinear points
    p = Point(1, 1)
    q = Point(2, 2)
    r = Point(3, 3)
    result = OrientationChecker.orientation(p, q, r)
    print(f'Points are collinear {result} (Expected: 0)')