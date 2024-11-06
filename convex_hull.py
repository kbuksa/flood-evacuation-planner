from plotter import Plotter
from orientation_checker import OrientationChecker
from point import Point

class ConvexHullGenerator:

    def __init__(self, points, hull, left_num, hull_num, i, j, missing_points):
        self.points = points
        self.hull = hull
        self.left_num = left_num
        self.hull_num = hull_num
        self.i = i
        self.j = j
        self.missing_points = missing_points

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
            elif self.points[i].get_x() == left_x and self.points[
                i].get_y() < self.points[self.left_num].get_y():
                left_x = self.points[i].get_x()
                self.left_num = i

    def find_missing_points(self):
        hull_number_set = set(self.hull_num)
        in_another_set = self.j in hull_number_set
        if len(self.hull) > 1 and in_another_set == False and self.hull[
            len(self.hull) - 2].distance_to(self.points[self.j]) < self.hull[
            len(self.hull) - 2].distance_to(self.hull[len(self.hull) - 1]):
            line = OrientationChecker(
                Point(self.hull[len(self.hull) - 2].get_x(),
                      self.hull[len(self.hull) - 2].get_y()),
                Point(self.points[self.j].get_x(),
                      self.points[self.j].get_y()),
                Point(self.hull[len(self.hull) - 1].get_x(),
                      self.hull[len(self.hull) - 1].get_y()))
            if line.orientation() == 0:
                if (self.j in self.missing_points) == False:
                    self.missing_points.append(self.j)

    def add_missing_points(self):
        if self.missing_points != []:
            if len(self.missing_points) == 1:
                self.hull.append(Point(self.hull[len(self.hull) - 1].get_x(),
                                       self.hull[len(self.hull) - 1].get_y()))
                self.hull[len(self.hull) - 2] = Point(
                    self.points[self.missing_points[0]].get_x(),
                    self.points[self.missing_points[0]].get_y())
                self.hull_num.append(self.hull_num[len(self.hull_num) - 1])
                self.hull_num[len(self.hull) - 2] = self.missing_points[0]
                # self.i = self.i + 1
            elif len(self.missing_points) > 1:
                len_mp = len(self.missing_points)
                for i in range(len_mp):
                    for j in range(len_mp - i - 1):
                        if (self.points[self.missing_points[j]].distance_to(
                                self.hull[len(self.hull_num) - 2]) >
                                self.points[
                                    self.missing_points[j + 1]].distance_to(
                                        self.hull[len(self.hull_num) - 2])):
                            self.missing_points[j], self.missing_points[
                                j + 1] = (
                            self.missing_points[j + 1], self.missing_points[j])

                last_point = Point(self.hull[len(self.hull) - 1].get_x(),
                                   self.hull[len(self.hull) - 1].get_y())
                last_point_num = self.hull_num[len(self.hull_num) - 1]
                self.hull.pop()
                self.hull_num.pop()
                for i in range(len_mp):
                    self.hull.append(
                        Point(self.points[self.missing_points[i]].get_x(),
                              self.points[self.missing_points[i]].get_y()))
                    self.hull_num.append(self.missing_points[i])
                    print(self.missing_points[i])
                self.hull.append(last_point)
                self.hull_num.append(last_point_num)
        self.missing_points.clear()

    def find_convex_hull(self):
        # Find convex hull
        # set the first point as the first checked point
        # unless the first point is on the hull
        if self.left_num == 0:
            end_point_num = 1
        else:
            end_point_num = 0
        point_on_hull = Point(self.points[self.left_num].get_x(),
                              self.points[self.left_num].get_y())
        point_on_hull_num = self.left_num
        self.i = 0
        while end_point_num != self.left_num and self.i < len(self.points):
            self.hull.append(
                Point(point_on_hull.get_x(), point_on_hull.get_y()))
            self.hull_num.append(point_on_hull_num)
            end_point = Point(self.points[0].get_x(), self.points[0].get_y())
            end_point_num = 0
            for self.j in range(0, len(self.points)):
                orientation_points = OrientationChecker(
                    Point(self.hull[self.i].get_x(),
                          self.hull[self.i].get_y()),
                    Point(self.points[self.j].get_x(),
                          self.points[self.j].get_y()),
                    Point(end_point.get_x(), end_point.get_y()))
                var = orientation_points.orientation()
                if (end_point_num == point_on_hull_num) or (var == 2):
                    end_point = Point(self.points[self.j].get_x(),
                                      self.points[self.j].get_y())
                    end_point_num = self.j
                # Looking for the missing points that lie on the same line
                self.find_missing_points()
            self.add_missing_points()
            point_on_hull = Point(end_point.get_x(), end_point.get_y())
            point_on_hull_num = end_point_num
            self.i = len(self.hull)
        self.j = 0
        self.hull.append(Point(self.hull[0].get_x(),self.hull[0].get_y()))
        for self.j in range(0, len(self.points)):
            self.find_missing_points()
        self.add_missing_points()
        self.hull.pop()

    def output_data(self,output_file_name):
        with open(output_file_name, 'w') as output_data:
            output_data.writelines('id,x,y'+'\n')
            for i in range(len(self.hull_num)):
                order = (str(self.hull_num[i] + 1) + ',' + str(
                    self.hull[i].get_x()) + ',' + str(self.hull[i].get_y()))
                output_data.writelines(order + '\n')

    def visualize(self):
        plotter = Plotter(self.points, self.hull,
                          title="Convex Hull Visualization")
        plotter.plot()

def main():
    convex_hull = ConvexHullGenerator([],[], 0, [], 0, 0, [])
    input_file_name = 'input.csv'
    convex_hull.read_points(input_file_name)
    convex_hull.find_left_point()
    convex_hull.find_convex_hull()
    output_file_name = 'output.csv'
    convex_hull.output_data(output_file_name)
    convex_hull.visualize()

if __name__ == '__main__':
    main()