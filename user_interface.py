from point import Point

class UserInterface():
    def input_triplet_points(self):
        '''
        User to enter three points (p, q, r) as x,y coordinates.
        Returns the points as Point objects
        '''
        # Assigning points p, q, and r
        print("Enter the coordinates for point p (x,y):")
        p_x = float(input("Enter the x-coordinate of point p: "))
        p_y = float(input("Enter the y-coordinate of point p: "))

        print("Enter the coordinates for point q (x,y):")
        q_x = float(input("Enter the x-coordinate of point q: "))
        q_y = float(input("Enter the y-coordinate of point q: "))

        print("Enter the coordinates for point r (x,y):")
        r_x = float(input("Enter the x-coordinate of point r: "))
        r_y = float(input("Enter the y-coordinate of point r: "))

        # Setting Point instances for each point
        p = Point (p_x, p_y)
        q = Point (q_x, q_y)
        r = Point (r_x, r_y)

        return p,q,r