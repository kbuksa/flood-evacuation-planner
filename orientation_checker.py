from user_interface import UserInterface

class OrientationChecker: 
   
   def __init__(self):
        """
        Ask user for p, q and r coordinates from the UserInterface class. 
        """
        pass
       
   
   def determine_orientation(self, p, q, r):
        """
        Determine the orientation of three points.

        The parameters being p,q, and r as the points to determine orientation.
        Returns 1 if clockwise, 2 if counterclockwise, 0 if colinear.
        """
        val = ((q.get_y() - p.get_y()) * (r.get_x() - q.get_x()) - 
               (q.get_x() - p.get_x()) * (r.get_y() - q.get_y()))
        return val
   
   def orientation_type (self, p, q, r):
        """
        Determine the orientation type of three points: p,q, and r.

        Returns a string indicating the orientation: 'counter-clockwise', 
        'clockwise', or 'colinear'.
        """
        val = self.determine_orientation(p, q, r)
        if val > 0:
            return 'counter-clockwise'
        elif val < 0:
            return 'clockwise'
        else:
            return 'colinear'