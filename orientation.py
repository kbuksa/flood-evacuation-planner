class OrientationChecker: 

    def orientation (p, q, r):
        '''Creating a class to check the triplet orientation.''' 
        val = (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y)
        #allocating determinant method given for orientation 
        if val > 0:
            return 1 #putting 1 for clockwise turn
        elif val < 0:
            return 2 #putting 2 for anticlockwise turn
        else:
            return 0 #putting 0 to indicate points are colinear