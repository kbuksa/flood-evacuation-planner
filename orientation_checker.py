from user_interface import UserInterface

class OrientationChecker: 
   
   def __init__(self):
        """
        Ask user for p, q and r coordinates from the UserInterface class. 
        """
        self.ui = UserInterface()
        self.p, self.q, self.r = self.ui.input_triplet_points()
       
   
   def determine_orientation(self, p,q,r):
       '''
        Creating a class to check the triplet orientation.
        ''' 
       val = (q.get_y() - p.get_y()) * (r.get_x() - q.get_x()) 
       - (q.get_x() - p.get_x()) * (r.get_y() - q.get_y())
        #Allocating determinant method given for orientation

       return val
   
   def orientation_type (self):
        '''Generates the corresponding orientation result.
        '''
        val = self.determine_orientation(self.p, self.q, self.r)
        if val > 0:
            return 'clockwise'
        elif val < 0:
            return 'anticlockwise'
        else:
            return 'colinear'