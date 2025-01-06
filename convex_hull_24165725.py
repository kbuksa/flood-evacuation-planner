from plotter import Plotter
from orientation_checker import OrientationChecker
from point import Point
import numpy as np
# numpy is only used for code detection

class ConvexHullGenerator:

    def __init__(self, points, hull, left_num, hull_num, end_point_num, i, j,
                 missing_points):
        self.points = points
        self.hull = hull
        self.left_num = left_num
        self.hull_num = hull_num
        self.end_point_num = end_point_num
        self.i = i
        self.j = j
        self.missing_points = missing_points

    def generate_random_points(self, num_points, x, y):
        """
        Generate a random set of two-dimensional integer points
        :param num_points: number of points
        :param x: x coordinate range (min, max)
        :param y_: y coordinate range (min, max)
        :return: points(list)
        """
        x_coords = np.random.randint(x[0], x[1] + 1, size=num_points)
        y_coords = np.random.randint(y[0], y[1] + 1, size=num_points)
        print(type(int(x_coords[0])))
        for i in range(num_points):
            self.points.append(Point(int(x_coords[i]), int(y_coords[i])))

    def distance_to(self, point_1, point_2):
        """
        Calculate the distance between point_1 and point_2
        """
        return ((point_1.get_x() - point_2.get_x()) ** 2 + (
                    point_1.get_y() - point_2.get_y()) ** 2) ** 0.5

    def read_points(self, input_file_name):
        """
        Read points data from csv file.
        Store these Point objects in the list 'points
        """
        self.points = []
        with open(input_file_name, 'r') as input_data:
            # Read the first line and ignore it
            input_data.readline()
            line_data = input_data.readlines()
            i = 0
            # Read data by rows
            for line in line_data:
                number_list = line.split(",")
                # Convert each element to an integer and loop through it
                number_list = [int(number_list[i]) for i in
                               range(len(number_list))]
                # Read each point and store it as a point class
                self.points.append(
                    Point(number_list[1], number_list[2], None, None))
                i = i + 1

    def find_left_point(self):
        """
        Find the serial number of the leftmost point.
        When there are multiple points on the left,
        select the point in the bottom left corner
        """
        left_x = self.points[0].get_x()
        for i in range(1, len(self.points)):
            if self.points[i].get_x() < left_x:
                left_x = self.points[i].get_x()
                self.left_num = i
            elif self.points[i].get_x() == left_x and self.points[
                i].get_y() < self.points[self.left_num].get_y():
                left_x = self.points[i].get_x()
                self.left_num = i

    def find_missing_points(self):
        """
        For the case where more than one point exists on a line,
        find the sequence number of the point that was missed
        because of the sequence number order.
        """
        hull_number_set = set(self.hull_num)
        # Orientation_checker will not work if there are multiple points
        # on the last edge of the convex hull.
        # To ensure that the convex hull is closed, we need to check whether
        # the starting point is on an edge.
        if len(hull_number_set) > 3 and self.j == 0:
            self.end_point_num = self.left_num
        in_another_set = self.j in hull_number_set
        # Make sure the points are not on the hull
        if (len(self.hull) > 1 and in_another_set == False and
                self.distance_to(
                self.hull[len(self.hull) - 2], self.points[self.j]) <
                self.distance_to(
                    self.hull[len(self.hull) - 2],
                    self.hull[len(self.hull) - 1])):
            line = OrientationChecker().orientation_type(
                Point(self.hull[len(self.hull) - 2].get_x(),
                      self.hull[len(self.hull) - 2].get_y(), None, None),
                Point(self.points[self.j].get_x(),
                      self.points[self.j].get_y(), None, None),
                Point(self.hull[len(self.hull) - 1].get_x(),
                      self.hull[len(self.hull) - 1].get_y(), None, None))
            if line == 'colinear':
                # Add the missing point to the 'missing_points' list
                if (self.j in self.missing_points) == False:
                    self.missing_points.append(self.j)

    def add_missing_points(self):
        """
        Add the missing points to the convex hull
        """
        if self.missing_points != []:
            # When there is only one missing point, add it directly
            if len(self.missing_points) == 1:
                self.hull.append(Point(self.hull[len(self.hull) - 1].get_x(),
                                       self.hull[len(self.hull) - 1].get_y(),
                                       None, None))
                self.hull[len(self.hull) - 2] = Point(
                    self.points[self.missing_points[0]].get_x(),
                    self.points[self.missing_points[0]].get_y(),
                    None, None)
                self.hull_num.append(self.hull_num[len(self.hull_num) - 1])
                self.hull_num[len(self.hull) - 2] = self.missing_points[0]
            # When there are multiple missing points,
            # find their relative positions by distance ordering
            elif len(self.missing_points) > 1:
                len_mp = len(self.missing_points)
                # The order is determined by bubble sort
                for i in range(len_mp):
                    for j in range(len_mp - i - 1):
                        if (self.distance_to(
                                self.points[self.missing_points[j]], self.hull[
                                    len(self.hull_num) - 2]) > self.distance_to(
                                self.points[self.missing_points[j + 1]],
                                self.hull[len(self.hull_num) - 2])):
                            self.missing_points[j], self.missing_points[
                                j + 1] = (
                            self.missing_points[j + 1], self.missing_points[j])
                # Add those points to the hull list
                last_point = Point(self.hull[len(self.hull) - 1].get_x(),
                                   self.hull[len(self.hull) - 1].get_y(),
                                   None, None)
                last_point_num = self.hull_num[len(self.hull_num) - 1]
                self.hull.pop()
                self.hull_num.pop()
                for i in range(len_mp):
                    self.hull.append(
                        Point(self.points[self.missing_points[i]].get_x(),
                              self.points[self.missing_points[i]].get_y(),
                              None, None))
                    self.hull_num.append(self.missing_points[i])
                    print(self.missing_points[i])
                self.hull.append(last_point)
                self.hull_num.append(last_point_num)
        self.missing_points.clear()

    def find_convex_hull(self):
        """
        Find convex hull
        set the first point as the first checked point
        unless the first point is on the hull
        """
        if self.left_num == 0:
            self.end_point_num = 1
        else:
            self.end_point_num = 0
        point_on_hull = Point(self.points[self.left_num].get_x(),
                              self.points[self.left_num].get_y(),
                              None, None)
        point_on_hull_num = self.left_num
        self.i = 0
        while self.end_point_num != self.left_num and self.i < len(self.points):
            # Add detected points on the convex hull to the convex hull list
            self.hull.append(
                Point(point_on_hull.get_x(), point_on_hull.get_y(), None,
                      None))
            self.hull_num.append(point_on_hull_num)
            end_point = Point(self.points[0].get_x(), self.points[0].get_y(),
                              None, None)
            self.end_point_num = 0
            # For each point in the cyclic point set,
            # find the one that satisfies that there does not exist any point
            # to the left of the line connecting this point
            # with the last point on the convex hull
            for self.j in range(0, len(self.points)):
                var = OrientationChecker().orientation_type(
                    Point(self.hull[self.i].get_x(),
                          self.hull[self.i].get_y(), None, None),
                    Point(self.points[self.j].get_x(),
                          self.points[self.j].get_y(), None, None),
                    Point(end_point.get_x(), end_point.get_y(), None,
                          None))
                if (self.end_point_num == point_on_hull_num) or (
                        var == 'clockwise'):
                    end_point = Point(self.points[self.j].get_x(),
                                      self.points[self.j].get_y(), None,
                                      None)
                    self.end_point_num = self.j
                # Looking for the missing points that lie on the same line
                self.find_missing_points()
            self.add_missing_points()
            point_on_hull = Point(end_point.get_x(), end_point.get_y(),
                                  None, None)
            point_on_hull_num = self.end_point_num
            self.i = len(self.hull)
        # Find whether there are missing points between the last convex hull
        # point and the starting point
        self.j = 0
        self.hull.append(Point(self.hull[0].get_x(),self.hull[0].get_y(),
                               None, None))
        for self.j in range(0, len(self.points)):
            self.find_missing_points()
        self.add_missing_points()
        self.hull.pop()

    def output_data(self,output_file_name):
        """
        Writer the convex hull points to the csv file in order
        """
        with open(output_file_name, 'w') as output_data:
            output_data.writelines('id,x,y'+'\n')
            for i in range(len(self.hull_num)):
                order = (str(self.hull_num[i] + 1) + ',' + str(
                    self.hull[i].get_x()) + ',' + str(self.hull[i].get_y()))
                output_data.writelines(order + '\n')

    def visualize(self):
        """
        Using plotter class to visualize the convex hull
        """
        plotter = Plotter(self.points, self.hull,
                          title="Convex Hull Visualization")
        plotter.plot()

def main():
    convex_hull = ConvexHullGenerator([],[], 0, [], 0, 0, 0, [])

    # To generate a random array to test the code,please use the following code,
    # and comment out the code below.
    # num_points = int(input("Enter number of points: "))
    # x_min = input("Enter x-range min (int) : ")
    # x_max = input("Enter x-range max (int) : ")
    # x_range = (int(x_min), int(x_max))
    # y_min = input("Enter y-range min (int) : ")
    # y_max = input("Enter y-range max (int) : ")
    # y_range = (int(y_min), int(y_max))
    # convex_hull.generate_random_points(num_points, x_range, y_range)
    # convex_hull.find_left_point()
    # convex_hull.find_convex_hull()
    # output_file_name = 'output.csv'
    # convex_hull.output_data(output_file_name)
    # convex_hull.visualize()

    input_file_name = 'input.csv'
    convex_hull.read_points(input_file_name)
    convex_hull.find_left_point()
    convex_hull.find_convex_hull()
    output_file_name = 'output.csv'
    convex_hull.output_data(output_file_name)
    convex_hull.visualize()

if __name__ == '__main__':
    main()

