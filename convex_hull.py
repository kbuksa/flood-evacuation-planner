from plotter import Plotter
import csv
from point import Point
from orientation_checker import OrientationChecker

class ConvexHull():  

    def ReadPointsFromCSV(self, file_path='assignment-team-gecko/input.csv'):
        # File path specified due to local machine settings (i.e subfolder)
        points = []  # Initialise points list
        # Check if the file exists
        with open(file_path, 'r') as f: # Open file at filePath
            reader = csv.reader(f)  # Read each line in the file
            header = next(reader)  # Skip the first line (headers)
        
            print(f"Header: {header}")
            
            for row in reader:
                x = int(row[1])  # Convert x-coordinate to integer
                y = int(row[2])  # Convert y-coordinate to integer
                points.append(Point(x, y))  # Add the point to the list

            # URL Reference for reading row in reader as citation: 
            # https://www.geeksforgeeks.org/reading-rows-from-a-csv-file-in-python/

            print(f"Points read: {points}") # Points printed for verification
        return points  # Return the list of points    

    # Function WritePointsToCSV(filePath, points)
    def WritePointstoCSV(self, filePath, points):
        with open(filePath, 'w', newline='') as csv_file: 
        # Open file at filePath in write mode
                writer = csv.writer(csv_file)
                writer.writerow(['x','y'])
            # Write point.x and point.y to the file
                for point in points:
                    writer.writerow([point.get_x(), point.get_y()])

    # Function for finding LeftMostPoint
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

    # Function GiftWrapping(points)
    def GiftWrapping(self, points):
        P = [] # Initialize P as an empty list
        pointOnHull = self.LeftMostPoint(points)
        P.append(points[pointOnHull])
        
        print(f"Starting with point {points[pointOnHull]}")

        orientation_checker = OrientationChecker()

        while True: # Create an instance of OrientationChecker as checker
            endpoint = points[0] #Start with the first point in points
            found_new_endpoint = False
            # To check if endpoint is updated

            # Repeat until endpoint == P[0]
            for s in points:  
                if s == points[pointOnHull]: 
                    continue

                orientation = orientation_checker.determine_orientation
                (points[pointOnHull], endpoint, s)
                # Debugging test to check orientation (with GenAI assistance)
                print(f"Checking orientation between {points[pointOnHull]}, 
                      {endpoint}, and {s}: {orientation}")

                # Taking determine_orientation with three points: pointOnHull, endpoint and s
                if orientation > 0 or (orientation == 0 and endpoint == points[0]):
                # Counter-clockwise orientation and special condition to break tie for first point [0]
                #Debugging assistance with Gen AI assistance in implementing special condition 
                    print(f"Updating endpoint to {s}")
                    endpoint = s
                    found_new_endpoint = True
                   #Update endpoint to current point
            
            if not found_new_endpoint:
                print("End of hull reached, closing the loop.")
                break
            
            P.append(endpoint) # Add endpoint to P  // Include endpoint in the convex hull
            pointOnHull = points.index(endpoint)  # Move to the next point on the hull
            print(f"Added {endpoint} to hull")

            if endpoint == P[0]:
                break
        
        print(f"Convex Hull: {P}")
        return P #Return the points forming the convex hull

    # Function PlotConvexHull(points, hull)
    def PlotConvexHull(self, points, hull):
        plotter = Plotter(points, hull)
        plotter.plot() # Call the plot method on the Plotter instance

def main(): # Start of Main Program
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