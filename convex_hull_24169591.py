from plotter import Plotter
from point import Point
from orientation_checker import OrientationChecker

class ConvexHull():  

    def ReadPointsFromCSV(self, file_path='assignment-team-gecko/input.csv'):
        '''
        Read points from input.csv as taught from lecture. 
        Returns x and y points as integers and added into a list.
        '''
        # File path specified due to local machine settings (i.e subfolder)
        points = []  
        with open(file_path, 'r') as f:
            lines = f.readlines()
            header = lines[0].strip().split(',') 
            # Strip header line and split each point by comma
            print(f"Header: {header}")
            
            for row in lines[1:]:
                row = row.strip().split(',')
                id = row [0]
                x = int(row[1])
                y = int(row[2])
                points.append(Point(id, x, y)) 
                # Point added to the list with rows stripped and split by ','

            print(f"Points read: {points}")
        return points  # Return the list of points    
   
    # URL Reference for reading row in reader as citation: 
    # https://www.geeksforgeeks.org/reading-rows-from-a-csv-file-in-python/


    def WritePointstoCSV(self, filePath, points):
        '''
        Function to write points to output.csv as taught from lecture. 
        '''
        with open(filePath, 'w', newline='') as n: 
               n.write('x,y\n') # Writes column names followed by a line break.
               for point in points:
                    n.write(f"{point.get_x()}, {point.get_y()}\n")
    # ChatGPT was used as assistance to debug in writing column names (line 38)

    def LeftMostPoint(self,points):
        '''Finding the Left Most Point
        '''
        left_most_index = 0
        for i in range(1, len(points)):
            if points[i].get_x() < points[left_most_index].get_x():
                left_most_index = i
            elif points [i].get_x() == points [left_most_index].get_x():
                if points [i].get_y() > points [left_most_index].get_y():
                    left_most_index = i
        return left_most_index #finding left most point
    # URL Reference for finding LeftMostPoint as citation:
    # https://www.geeksforgeeks.org/convex-hull-using-jarvis-algorithm-or-wrapping/


    def GiftWrapping(self, points):
        '''
        Function for GiftWrapping. Returns points to form the convex hull.
        '''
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

                orientation = orientation_checker.determine_orientation(points[pointOnHull], endpoint, s)
                print(f"Checking orientation between {points[pointOnHull]}, {endpoint}, and {s}: {orientation}")
                # Calculate orientation of three points to be put into hull

                if orientation > 0 or (orientation == 0 and endpoint == points[0]):
                # Counter-clockwise orientation and special condition to 
                # break tie for first point [0]
                    print(f"Updating endpoint to {s}")
                    endpoint = s
                    found_new_endpoint = True
                   # Update endpoint to current point
            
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
        '''
        Function to plot convex hull
        '''
        plotter = Plotter(points, hull)
        plotter.plot() 
    # Call the plot method on the Plotter instance

def main():
    file_path = 'assignment-team-gecko/input.csv'
    convex_hull = ConvexHull()
    points = convex_hull.ReadPointsFromCSV(file_path)
    if not points:
        print("No points to process.")
        return
    hull = convex_hull.GiftWrapping(points)
    convex_hull.WritePointstoCSV('assignment-team-gecko/output.csv', hull) 
    convex_hull.PlotConvexHull(points, hull)

# End of Main Program
if __name__ == '__main__':
    main()