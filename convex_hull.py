from plotter import Plotter
from orientation_checker import OrientationChecker
from point import Point

class ConvexHullGenerator:

    def __init__(self, points, hull, left_num, hull_num, i, j):
        self.points = points
        self.hull = hull
        self.left_num = left_num
        self.hull_num = hull_num
        self.i = i
        self.j = j

    def read_points(self, input_file_name):
        """
        Read points data from csv file.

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
                # Store these Point objects in a points list
                self.points.append(Point(number_list[1], number_list[2]))
                i = i + 1

    def find_left_point(self):
        # Find the number of the leftmost point
        left_x = self.points[0].get_x()
        for i in range(1, len(self.points)):
            if self.points[i].get_x() < left_x:
                left_x = self.points[i].get_x()
                self.left_num = i

    def find_missing_points(self):
        """

        """
        hull_number_set = set(self.hull_num)
        in_another_set = self.j in hull_number_set
        if len(self.hull) > 1 and in_another_set == False and self.hull[
            len(self.hull) - 2].distance_to(self.points[self.j]) < self.hull[
            len(self.hull) - 2].distance_to(self.hull[len(self.hull) - 1]):
            line = OrientationChecker(
                Point(self.hull[len(self.hull) - 2].get_x(),
                      self.hull[len(self.hull) - 2].get_y()),
                Point(self.points[self.j].get_x(), self.points[self.j].get_y()),
                Point(self.hull[len(self.hull) - 1].get_x(),
                      self.hull[len(self.hull) - 1].get_y()))
            if line.orientation() == 0:
                # Redundancy!!!!
                self.hull.append(Point(self.hull[len(self.hull) - 1].get_x(),
                                  self.hull[len(self.hull) - 1].get_y()))
                self.hull[len(self.hull) - 1] = Point(self.points[self.j].get_x(),
                                            self.points[self.j].get_y())
                self.hull_num.append(self.hull_num[len(self.hull_num) - 1])
                self.hull_num[len(self.hull) - 1] = self.j
                self.i = self.i + 1

    def find_convex_hull(self):
        # Find convex hull
        end_point_num = 0
        point_on_hull = Point(self.points[self.left_num].get_x(),
                              self.points[self.left_num].get_y())
        point_on_hull_num = self.left_num
        self.i = 0

        while end_point_num != self.left_num and self.i < len(self.points):
            # while left_num != hull_number[0]:
            # for i in range(0, len(points)):
            self.hull.append(Point(point_on_hull.get_x(), point_on_hull.get_y()))
            self.hull_num.append(point_on_hull_num)
            end_point = Point(self.points[0].get_x(), self.points[0].get_y())
            end_point_num = 0
            for self.j in range(0, len(self.points)):
                orientation_points = OrientationChecker(
                    Point(self.hull[self.i].get_x(), self.hull[self.i].get_y()),
                    Point(self.points[self.j].get_x(), self.points[self.j].get_y()),
                    Point(end_point.get_x(), end_point.get_y()))
                var = orientation_points.orientation()

                if (end_point_num == point_on_hull_num) or (var == 2):
                    end_point = Point(self.points[self.j].get_x(),
                                      self.points[self.j].get_y())
                    end_point_num = self.j

                # Looking for the missing points that lie on the same line
                self.find_missing_points()
            point_on_hull = Point(end_point.get_x(), end_point.get_y())
            point_on_hull_num = end_point_num
            self.i = self.i + 1

        for self.j in range(0, len(self.points)):
            hull_number_set = set(self.hull_num)
            in_another_set = self.j in hull_number_set
            if (in_another_set == False and
                    self.hull[0].distance_to(self.points[self.j]) <
                    self.hull[0].distance_to(self.hull[len(self.hull) - 1])):
                line = OrientationChecker(
                    Point(self.hull[0].get_x(), self.hull[0].get_y()),
                    Point(self.points[self.j].get_x(), self.points[self.j].get_y()),
                    Point(self.hull[len(self.hull) - 1].get_x(),
                          self.hull[len(self.hull) - 1].get_y()))
                if line.orientation() == 0:
                    self.hull.append(Point(self.hull[len(self.hull) - 1].get_x(),
                                      self.hull[len(self.hull) - 1].get_y()))
                    self.hull[len(self.hull) - 1] = Point(self.points[self.j].get_x(),
                                                self.points[self.j].get_y())
                    self.hull_num.append(self.hull_num[len(self.hull_num) - 1])
                    self.hull_num[len(self.hull) - 1] = self.j

    def output_data(self,output_file_name):
        order_points = set()
        hull_number_set = set(self.hull_num)
        j = 0
        with open(output_file_name, 'w') as output_data:
            output_data.writelines('id,x,y'+'\n')
            for i in hull_number_set:
                positon = self.hull_num.index(i)
                order = (str(i + 1) + ',' + str(self.hull[positon].get_x()) +
                         ',' + str(self.hull[positon].get_y()))
                output_data.writelines(order + '\n')

def main():
    convex_hull = ConvexHullGenerator([],[], 0, [], 0, 0)
    input_file_name = 'input.csv'
    convex_hull.read_points(input_file_name)
    convex_hull.find_left_point()
    convex_hull.find_convex_hull()
    output_file_name = 'output.csv'
    convex_hull.output_data(output_file_name)


    # # print(len(hull))
    # for i in range(0, len(convex_hull.hull)):
    #     print(convex_hull.hull_num[i])
    #     print(convex_hull.hull[i].get_x(), convex_hull.hull[i].get_y())
    # print("number of hull:", len(convex_hull.hull))



if __name__ == '__main__':
    main()