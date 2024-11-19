from user_interface import UserInterface

class OrientationChecker: 
   
   def __init__(self):
        """
        Ask user for p, q and r coordinates from the UserInterface class. 
        """
        pass
       
   
   def determine_orientation(self, p, q, r):
        '''
        Creating a class to check the triplet orientation.
        Returns orientation type of p, q, and r:
        val > 0: counter-clockwise
        val < 0: clockwise
        val = 0: colinear
        ''' 
        val = ((q.get_y() - p.get_y()) * (r.get_x() - q.get_x()) - 
               (q.get_x() - p.get_x()) * (r.get_y() - q.get_y()))
        #Allocating determinant method given for orientation

        return val
   
   def orientation_type (self, p, q, r):
        '''Generates the corresponding orientation result.
        '''
        val = self.determine_orientation(p, q, r)
        if val > 0:
            return 'counter-clockwise'
        elif val < 0:
            return 'clockwise'
        else:
            return 'colinear'