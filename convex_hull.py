import os
from plotter import Plotter
import csv
from point import Point
from orientation_checker import OrientationChecker

class ConvexHull:  

    def ReadPointsFromCSV(self, file_path='assignment-team-gecko/input.csv'):
        points = []  # Initialize points list
        # Check if the file exists
        if not os.path.exists(file_path):
            print(f"Error: The file '{file_path}' was not found.")
            return points  # Return empty list if the file doesn't exist
        
        with open(file_path, 'r') as f:  # Open file at filePath
            reader = csv.reader(f)  # Read each line in the file
            header = next(reader)  # Skip the first line (headers)
            
            # Debugging: Print the header to verify it is being read
            print(f"Header: {header}")
            
            for row in reader:
                try:
                    # Debugging: Print the current row being processed
                    print(f"Processing row: {row}")
                    
                    # Check that the row has at least two columns
                    if len(row) < 3:
                        print(f"Skipping row due to insufficient columns: {row}")
                        continue
                    
                    x = int(row[1])  # Convert x-coordinate to integer
                    y = int(row[2])  # Convert y-coordinate to integer
                    points.append(Point(x, y))  # Add the point to the list
                    
                except ValueError as e:
                    print(f"Skipping row due to conversion error: {row} (Error: {e})")
                except IndexError as e:
                    print(f"Skipping row due to missing data: {row} (Error: {e})")
        
        # After processing, print the points to verify
        print(f"Points read: {points}")
        return points  # Return the list of points
        

    # Function WritePointsToCSV(filePath, points)
    def WritePointstoCSV(self, filePath, points):
        with open(filePath, 'w', newline='') as csv_file: # Open file at filePath in write mode
                writer = csv.writer(csv_file)
                writer.writerow(['x','y'])
            # Write point.x and point.y to the file in the desired format
                for point in points:
                    writer.writerow([point.x, point.y])

    #Function for finding LeftMostPoint
    def LeftMostPoint(self, points):
        '''Finding the Left Most Point
        '''
        left_most_index = 0
        for i in range(1, len(points)):
            if points[i].x < points[left_most_index].x:
                left_most_index = i
            elif points [i].x == points [left_most_index].x:
                if points [i].y > points [left_most_index].y:
                    left_most_index = i
        return left_most_index #finding left most point
    
    #URL Reference for finding LeftMostPoint: https://www.geeksforgeeks.org/convex-hull-using-jarvis-algorithm-or-wrapping/

    # Function GiftWrapping(points)
    def GiftWrapping(self, points):
        P = [] # Initialize P as an empty list
        pointOnHull = self.LeftMostPoint(points)
        P.append(points[pointOnHull])
        endpoint = None #variable to set endpoint
        
        print(f"Starting with point {points[pointOnHull]}")

        while True: # Create an instance of OrientationChecker as checker
            endpoint = points[0] #Start with the first point in points
            # Repeat until endpoint == P[0]
            for s in points:  
                if s == points[pointOnHull]: 
                    continue
                
                if s == OrientationChecker.orientation(points[pointOnHull], endpoint, s) == 1:
                    print(f"Updating endpoint to {s}")
                    endpoint = s
                   #Update endpoint to current point

            if endpoint == P[0]:
                print("End of hull reached, closing the loop.")
                break
            P.append(endpoint) # Add endpoint to P  // Include endpoint in the convex hull
            pointOnHull = points.index(endpoint)  # Move to the next point on the hull
            print(f"Added {endpoint} to hull")
        
        print(f"Convex Hull: {P}")
        return P #Return the points forming the convex hull

    # Function PlotConvexHull(points, hull)
    def PlotConvexHull(self, points,hull):
        plotter = Plotter(points, hull)# Create an instance of Plotter with points and hull
        plotter.plot() # Call the plot method on the Plotter instance

def main(): # Start of Main Program
    file_path = 'assignment-team-gecko/input.csv'
    convex_hull = ConvexHull()
    points = convex_hull.ReadPointsFromCSV(file_path) # Read points from the CSV file
    if not points:
        print("No points to process.")
        return
    hull = convex_hull.GiftWrapping(points) # Compute the convex hull
    convex_hull.WritePointstoCSV('assignment-team-gecko/output.csv', hull) # Write the hull points to output.csv
    convex_hull.PlotConvexHull(points, hull) # Visualize the points and the convex hull

# End of Main Program
if __name__ == '__main__':
    main()