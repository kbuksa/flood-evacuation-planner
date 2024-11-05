from plotter import Plotter
import csv
from point import Point
from orientation_checker import OrientationChecker

class ConvexHull:

    def ReadPointsFromCSV(self,filePath): # Function ReadPointsFromCSV(filePath)
        points = [] #initialise points in input.csv
        with open(filePath, 'r') as csv_file: # Open file at filePath
            reader = csv.reader(csv_file)# Read each line in the file
            for line in reader: 
                if len(line) == 2:
                    try:
                        x, y = map(float, line) # Parse x and y coordinates from the line
                        points.append(Point(x,y))
                        print(f"Added point: ({x}, {y})")
                        # Create a Point object with x and y
                        # Add Point object to points list
                    except ValueError:
                        print(f"Skipping invalid line:{line}")
                    else:
                        print(f"Skipping invalid line:{line}")
        return points

    # Function WritePointsToCSV(filePath, points)
    def WritePointstoCSV(self, filePath, points):
        with open(filePath, 'w') as csv_file: # Open file at filePath in write mode

            for point in points:
                writer = csv.writer(csv_file, point.x + point.y, 
            delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL) 
            # Write point.x and point.y to the file in the desired format
            input.csv.close # Close the file

    #Function for finding LeftMostPoint
    def LeftMostPoint(self, points):
        '''Finding the Left Most Point
        '''
        min == 0
        for i in range(1, len(points)):
            if points [i].x << points [min].x:
                min = i
            elif points [i].x == points [min].x:
                if points [i].y > points [min].y:
                    min = i
        return min #finding left most point

    # Function GiftWrapping(points)
    def GiftWrapping(self, points):
        P = [] # Initialize P as an empty list
        pointOnHull = self.LeftMostPoint(points)
        P.append(pointOnHull)
        checker = OrientationChecker() # Add pointOnHull to P
        endpoint = None #variable to set endpoint
        while True: # Create an instance of OrientationChecker as checker
            endpoint = points[0] #Start with the first point in points
            # Repeat until endpoint == P[0]
            for s in points:  # For each point s in points do
                if s == points [pointOnHull]:
                    continue
                   #Update endpoint to current point
                if endpoint == pointOnHull or OrientationChecker(pointOnHull, endpoint, s):
                    endpoint = s
            if endpoint == points [0]:
                break
            P.append(endpoint) # Add endpoint to P  // Include endpoint in the convex hull
            pointOnHull = points.index(endpoint)  # Move to the next point on the hull
        return P #Return the points forming the convex hull

    # Function PlotConvexHull(points, hull)
    def PlotConvexHull(self, points,hull):
        plotter = Plotter(points, hull)# Create an instance of Plotter with points and hull
        plotter.plot() # Call the plot method on the Plotter instance

def main(): # Start of Main Program
    filePath = 'input.csv'
    convex_hull = ConvexHull()
    points = convex_hull.ReadPointsFromCSV(filePath) # Read points from the CSV file
    if not points:
        print("No points to process.")
        return
    hull = convex_hull.GiftWrapping(points) # Compute the convex hull
    convex_hull.WritePointstoCSV('output.csv', hull) # Write the hull points to output.csv
    convex_hull.PlotConvexHull(points, hull) # Visualize the points and the convex hull


# End of Main Program
if __name__ == '__main__':
    main()