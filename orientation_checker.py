from point import Point #imports point

class OrientationChecker: 
   
   def orientation (p,q,r): #Method
        '''
        Creating a class to check the triplet orientation.
        ''' 
        val = (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y)
        #Allocating determinant method given for orientation 

        if val > 0:
            return 1 #clockwise turn
        elif val < 0:
            return 2 #anticlockwise turn
        else:
            return 0 #points are colinear