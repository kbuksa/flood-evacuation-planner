from plotter import Plotter
from point import Point
from orientation_checker import OrientationChecker

class ConvexHull():  

    def ReadPointsFromCSV(self, file_path='assignment-team-gecko/input.csv'):
        """
        Read points from input.csv as taught from lecture. 
        Takes filepath as path to input CSV file.
        
        Returns a list of point objects (x and y).
        """
        points = []  
        with open(file_path, 'r') as f:
            lines = f.readlines()
            header = lines[0].strip().split(',') 
            print(f"Header: {header}")
            
            for row in lines[1:]:
                row = row.strip().split(',')
                id = row [0]
                x = int(row[1])
                y = int(row[2])
                
                points.append(Point(id, x, y)) 
                # Point added to the list with rows stripped and split by ','

            print(f"Points read: {points}")
        return points   
   
    # URL Reference for reading row in reader as citation: 
    # www.geeksforgeeks.org/reading-rows-from-a-csv-file-in-python/


    def WritePointstoCSV(self, filePath, points):
        """
        Writes points to a CSV file.

        Takes the filepath as path to the output CSV file and points as list of
        Point objects to write.
        """
        with open(filePath, 'w', newline='') as n: 
               n.write('x,y\n') 
               # Column names written followed by a line break
               for point in points:
                    n.write(f"{point.get_x()}, {point.get_y()}\n")
        # ChatGPT was used to debug in writing column names (line 38)

    def LeftMostPoint(self,points):
        """
        Find the leftmost point in a list of points.

        Takes the list of points as objects and returns and index of the
        leftmost point.
        """
        left_most_index = 0
        # First point is assumed to be the leftmost point
        for i in range(1, len(points)):
            if points[i].get_x() < points[left_most_index].get_x():
                left_most_index = i
            
            elif points [i].get_x() == points [left_most_index].get_x():
                if points [i].get_y() > points [left_most_index].get_y():
                    left_most_index = i

        return left_most_index
    
    # URL Reference for finding LeftMostPoint as citation:
    # www.geeksforgeeks.org/convex-hull-using-jarvis-algorithm-or-wrapping/


    def GiftWrapping(self, points):
        """
        Determine the convex hull using the Gift Wrapping algorithm.

        Takes the list of point objects and returns a list of points forming
        the convex hull.
        """
        P = []
        pointOnHull = self.LeftMostPoint(points)
        P.append(points[pointOnHull])
        print(f"Starting with point {points[pointOnHull]}")
        # P initialised with leftmost point for gift wrapping process

        orientation_checker = OrientationChecker()

        while True:
            endpoint = points[0]
            found_new_endpoint = False
            # To iterate through all given points and find the next point

            for s in points:  
                if s == points[pointOnHull]: 
                    continue

                orientation = orientation_checker.determine_orientation
                (points[pointOnHull], endpoint, s)
                print(f"Checking orientation between {points[pointOnHull]}, 
                      {endpoint}, and {s}: {orientation}")
                # Calculate orientation of three points to be put into hull

                if orientation > 0 or (orientation == 0 and 
                                       endpoint == points[0]):
                    print(f"Updating endpoint to {s}")
                    endpoint = s
                    
                    found_new_endpoint = True
                   # Endpoint updated to current point
            
            if not found_new_endpoint:
                print("End of hull reached, closing the loop.")
                break
            
            P.append(endpoint)
            pointOnHull = points.index(endpoint)
            print(f"Added {endpoint} to hull")
            # Endpoint to hull printed once the next point is found and added

            if endpoint == P[0]:
                break
        
        print(f"Convex Hull: {P}")
        return P
    # Debugging assistance with Gen AI assistance in implementing 
    # special condition (lines 79 and 84) 


    def PlotConvexHull(self, points, hull):
        """
        Points to be plotted of the convex hull.

        Takes the list of all point objects and hull as list of points forming
        the convex hull. 
        """
        plotter = Plotter(points, hull)
        plotter.plot() 
        # Calls the plot method on the Plotter instance

def main():
    """
    Test of convex hull programme in main function
    """
    file_path = 'assignment-team-gecko/input.csv'
    convex_hull = ConvexHull()
    points = convex_hull.ReadPointsFromCSV(file_path)
    if not points: # Check if there are no points
        print("No points to process.")
        return
    hull = convex_hull.GiftWrapping(points)
    convex_hull.WritePointstoCSV('assignment-team-gecko/output.csv', hull) 
    convex_hull.PlotConvexHull(points, hull)

if __name__ == '__main__':
    main()