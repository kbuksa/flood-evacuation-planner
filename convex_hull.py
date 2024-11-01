from plotter import Plotter
from orientation_checker import OrientationChecker
from point import Point

def read_points(input_file_name):
    """
    Read each point and store it as a point class,
    then store these Point objects in a points list
    """
    points = []
    with open(input_file_name, 'r') as input_data:
        # Read the first line to ignore it
        input_data.readline()
        line_data = input_data.readlines()
        i = 0
        for line in line_data:
            number_list = line.split(",")
            # Convert each element to a float and loop through it
            number_list = [float(number_list[i]) for i in
                           range(len(number_list))]
            points.append(Point(number_list[1], number_list[2]))
            i = i + 1
    return points

def find_left_point():
    pass

def find_missing_points(hull_number, points, hull, i, j):
    """

    """
    hull_number_set = set(hull_number)
    in_another_set = j in hull_number_set
    if len(hull) > 1 and in_another_set == False and hull[
        len(hull) - 2].distance_to(points[j]) < hull[
        len(hull) - 2].distance_to(hull[len(hull) - 1]):
        line = OrientationChecker(
            Point(hull[len(hull) - 2].get_x(), hull[len(hull) - 2].get_y()),
            Point(points[j].get_x(), points[j].get_y()),
            Point(hull[len(hull) - 1].get_x(), hull[len(hull) - 1].get_y()))
        if line.orientation() == 0:
            # Redundancy!!!!
            hull.append(Point(hull[len(hull) - 1].get_x(),
                              hull[len(hull) - 1].get_y()))
            hull[len(hull) - 1] = Point(points[j].get_x(), points[j].get_y())
            hull_number.append(hull_number[len(hull_number) - 1])
            hull_number[len(hull) - 1] = j
            i = i + 1

def main():
    input_file_name = 'input.csv'
    points = read_points(input_file_name)
    # To test whether the reading is successful? ↓
    # for i in range(0, len(points)):
    #     print(points[i].get_x(), points[i].get_y())
    # print(len(points))

    print('calculate points that are part of the convex hull')
    hull = []

    # Find the number of the leftmost point
    left_x = points[0].get_x()
    left_num = 0
    for i in range(1, len(points)):
        if points[i].get_x() < left_x:
            left_x = points[i].get_x()
            left_num = i

    #hull.append(Point(points[left_num].get_x(), points[left_num].get_y()))
    # print(points[left_num].get_x(), points[left_num].get_y(), left_num)
    # print(hull[0].get_x(), hull[0].get_y())

    # Find convex hull (ing)
    # end_point = Point(points[0].get_x(), points[0].get_y())
    end_point_num = 0
    point_on_hull = Point(points[left_num].get_x(), points[left_num].get_y())
    point_on_hull_num = left_num
    i = 0
    hull_number = []
    while end_point_num != left_num and i < len(points):
    # while left_num != hull_number[0]:
    # for i in range(0, len(points)):
        hull.append(Point(point_on_hull.get_x(), point_on_hull.get_y()))
        hull_number.append(point_on_hull_num)
        end_point = Point(points[0].get_x(), points[0].get_y())
        end_point_num = 0
        for j in range(0, len(points)):
            orientation_points = OrientationChecker(
                Point(hull[i].get_x(),hull[i].get_y()),
                Point(points[j].get_x(), points[j].get_y()),
                Point(end_point.get_x(),end_point.get_y()))
            var = orientation_points.orientation()

            if (end_point_num == point_on_hull_num) or (var == 2) :
                end_point = Point(points[j].get_x(), points[j].get_y())
                end_point_num = j

            # Looking for the missing points that lie on the same line
            find_missing_points(hull_number, points, hull, i, j)
        point_on_hull = Point(end_point.get_x(), end_point.get_y())
        point_on_hull_num = end_point_num
        i = i + 1

    for j in range(0, len(points)):
        hull_number_set = set(hull_number)
        in_another_set = j in hull_number_set
        if in_another_set == False and hull[0].distance_to(points[j]) < hull[0].distance_to(hull[len(hull) - 1]):
            line = OrientationChecker(
                    Point(hull[0].get_x(), hull[0].get_y()),
                    Point(points[j].get_x(), points[j].get_y()),
                    Point(hull[len(hull) - 1].get_x(), hull[len(hull) - 1].get_y()))
            if line.orientation() == 0:
                    hull.append(Point(hull[len(hull) - 1].get_x(), hull[len(hull) - 1].get_y()))
                    hull[len(hull) - 1] = Point(points[j].get_x(), points[j].get_y())
                    hull_number.append(hull_number[len(hull_number) - 1])
                    hull_number[len(hull) - 1] = j

    # print(len(hull))
    for i in range(0, len(hull)):
        print(hull[i].get_x(), hull[i].get_y())
    print("number of hull:", len(hull))
    #if (end_point_num == point_on_hull_num) or (orientation_points.orientation == 1):
    # print('plot polygon and points')
    # plotter = Plotter(points, hull, title="Convex Hull Visualization")
    # plotter.plot()


if __name__ == '__main__':
    main()