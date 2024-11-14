from point import Point #imports point

class OrientationChecker: 
   
   def __init__(self): #Constructor
        '''
        Constructor for p,q, and r coordinates
        '''
        
        self.p = self.point_input('p') #Attributes
        self.q = self.point_input('q')
        self.r = self.point_input('r')
    
   def input_location(point_name): 
        """
        Ask user for Easting and Northing coordinates. 
        """
        print(f'Input for point {point_name}: ')
         # assigning Easting & Northing coordinates
    
        easting = float(input('Enter Easting Coordinate: '))
        northing = float(input('Enter Northing Coordinate: '))
        return Point(easting, northing) # Return Point object created
   
   def orientation (p,q,r): #Method
        '''
        Creating a class to check the triplet orientation.
        ''' 
        val = (q.get_y() - p.get_y()) * (r.get_x() - q.get_x()) 
        - (q.get_x() - p.get_x()) * (r.get_y() - q.get_y())
        #Allocating determinant method given for orientation 

        if val > 0:
            return 1 #clockwise turn
        elif val < 0:
            return 2 #anticlockwise turn
        else:
            return 0 #points are colinear