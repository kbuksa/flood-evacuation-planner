from point import Point #imports point

class OrientationChecker: 
   
   def __init__(self, p, q, r): #Constructor
        '''
        Constructor for p,q, and r coordinates
        '''
        self.p = p  # Attributes
        self.q = q
        self.r = r
        # self.p = self.point_input('p') #Attributes
        # self.q = self.point_input('q')
        # self.r = self.point_input('r')
    
   def input_location(point_name): 
        """
        Ask user for Easting and Northing coordinates. 
        """
        print(f'Input for point {point_name}: ')
         # assigning Easting & Northing coordinates
    
        easting = float(input('Enter Easting Coordinate: '))
        northing = float(input('Enter Northing Coordinate: '))
        return Point(easting, northing) # Return Point object created
   
   def orientation (self): #Method
        '''
        Creating a class to check the triplet orientation.
        ''' 
        val = ((self.q.get_y() - self.p.get_y()) *
               (self.r.get_x() - self.q.get_x()) -
               (self.q.get_x() - self.p.get_x()) *
               (self.r.get_y() - self.q.get_y()))
        #Allocating determinant method given for orientation

        if val > 0:
            var = 1 #clockwise turn
        elif val < 0:
            var = 2 #anticlockwise turn
        else:
            var = 0 #points are colinear
        return var