# Individual Diary

## Week 1

### Tasks Accomplished This Week

1.1 Create a personal branch

Create a branch on github and connect it to my local branch folder

1.2.Complete the code for Task 1

The goal of Task 1 is to ‘input’, ‘test (whether the point is in a defined box)’, and ‘output (whether the point is in a defined box)’ the coordinates of the user's location.

In this part, I chose to achieve the goals of the above three parts by creating three functions.

The `input_location()` function is used to enter the coordinates of the user's location. Initially, I chose to use `array` for storing the coordinates, but after reading about the goals of Task 3 and noticing the `point.py` file that had already been created, I realized that importing point.py and using the `class Point` for storing the coordinates might be a better option.
    
```python
my_location = point.Point(0, 0)
my_location.x = float(input("Easting:"))
my_location.y = float(input("Northing:"))
```
The function `if_in_region(my_location)` is used to check if a point is in a defined box. I use the if statement and return a Boolean value.

```python
    if (430000 <= my_location.x <= 465000) and (80000 <=my_location.y <= 95000) :
        return True
    else:
        return False
```
In the function `output_location(my_location)`, `if_in_region(my_location)` is used to confirm the output value.

```python
    point_location = if_in_region(my_location)
    if point_location == True:
        print("the point lies inside the defined box")
    else:
        print("You are outside this defined box, please quit the application")
```
### Relevant Commits
6adfb03c090042b5949c448b559b95d49e653056 update main.py start using point class

## Week 2

### Tasks Accomplished This Week

1.1 Complete the programming of the class `Point` 

In class `Point`, private variables `x` and `y` are created to store the latitude and longitude information of the point.

```python
def __init__(self, x, y):
        # Set private variables of easting and northing
        self.__x = x
        self.__y = y
```

The functions `get_x(self)` and `get_y(self)` perform external calls by returning the latitude and longitude values.

```python
    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y
```

The function that determines whether the point is within the defined area is added to the class `Point`.
```python
# Check if the entered coordinates is in the defined box
    def is_in_boundary(self, boundary_min, boundary_max):
        in_box = False
        # Bool variable that will dictate the return if you're in/out the boundary
        # Check if the entered coords are within the boundaries
        # Takes the appropriate tuple element for northing/easting
        if (boundary_min[0] <= self.__x <= boundary_max[0] and
            boundary_min[1] <= self.__y <= boundary_max[1]):
            # Set the boundary check as True (within the boundary)
            in_box = True
        return in_box  # Return the in_box check
```

### Relevant Commits
eabe798c78bd6e47d42751898484616ce4804c44 - updating point class

## Week 3

### Tasks Accomplished This Week

####  Part of Task 4 is completed 

The content of Task 4 can be divided into four stages: reading input.csv data, implementing gift wrapping algorithm, output the points on the convex hull as csv data, encapsulate this algorithm into classes.

This week I have focused on the first two stages.

1.1 Reading input.csv data

Firstly I used the `open()` function to open the file, and then the `readline()` function to read through the file line by line. The data is read directly as string type, so I used `split(",")` to extract the numbers and transformed them into float type, then they were stored as an object of class `Point`. These points are stored in list `points[]`.

```python
def read_points(input_file_name):
    points = []
    with open(input_file_name, 'r') as input_data:
        input_data.readline()
        line_data = input_data.readlines()  # or use: line_data = input_data.readlines()[1:]
        i = 0
        for line in line_data:
            number_list = line.split(",")
            # Convert each element to a float and loop through it
            number_list = [float(number_list[i]) for i in
                           range(len(number_list))]
            points.append(Point(number_list[1], number_list[2]))
            i = i + 1
    return points
```
1.2 Implementing gift wrapping algorithm

By looping and comparing, using for and if statements, the point with the smallest x-coordinate is found, which is the leftmost point in the point set and the first point on the convex hull to be determined.

```python
left_x = points[0].get_x()
    left_num = 0
    for i in range(1, len(points)):
        if points[i].get_x() < left_x:
            left_x = points[i].get_x()
            left_num = i
```

The gift wrapping algorithm is implemented according to the pseudocode given.

First the leftmost point is determined as the starting point, and by traversing the remaining points, the point on the second convex hull is found. The selection condition of the second point is that there is no point on the left side of the line between the two convex hull points, that is, the starting point, any point and the second point on the convex hull cannot show a counterclockwise relationship. After determining such a point, this point is set as the starting point and the above process is repeated until the convex hull is closed

```python
end_point_num = 0
    point_on_hull = Point(points[left_num].get_x(), points[left_num].get_y())
    point_on_hull_num = left_num
    i = 0
    while end_point_num != left_num and i < len(points):
        hull.append(Point(point_on_hull.get_x(), point_on_hull.get_y()))
        end_point = Point(points[0].get_x(), points[0].get_y())
        end_point_num = 0
        for j in range(0, len(points)):
            orientation_points = OrientationChecker(
                Point(hull[i].get_x(),hull[i].get_y()),
                Point(points[j].get_x(), points[j].get_y()),
                Point(end_point.get_x(),end_point.get_y()))
            var = orientation_points.orientation()
            if (end_point_num == point_on_hull_num) or (var == 2):
                end_point = Point(points[j].get_x(), points[j].get_y())
                end_point_num = j
        point_on_hull = Point(end_point.get_x(), end_point.get_y())
        point_on_hull_num = end_point_num
        i = i + 1
```

1.3 Modify the class OrientationChecker

Modify the class in `orientation_checker.py` to work with this code.

```python
   def __init__(self, p, q, r): 
        self.p = p  
        self.q = q
        self.r = r
```

```python
   def orientation (self): #Method
        val = ((self.q.get_y() - self.p.get_y()) * (self.r.get_x() - self.q.get_x()) - (self.q.get_x() - self.p.get_x()) * (self.r.get_y() - self.q.get_y()))
        if val > 0:
            var = 1 #clockwise turn
        elif val < 0:
            var = 2 #anticlockwise turn
        else:
            var = 0 #points are colinear
        return var
```

1.4 Existing problems

The output point set is different from the point set in the sample_output.csv file.
The polygon formed by points provided by sample_output.csv file do not contains all the points.


### Relevant Commits

4ee8d77875814f2332e3c07535c15d265cd01d04 - updating convex_hull.py and orientation_checker.py

## Week 4

### Tasks Accomplished This Week

####  Task 4 is almost completed

The gift wrapping algorithm is almost completed, however, since there may be many cases for the distribution of the point set, I am not sure that all the situations have been considered, so the code still need to be tested and debugged.

1.1 Solve the collinear problem of points on the hull

While testing the input.csv file, I found that my algorithm missed some collinear points and found some collinear points.
Upon inspection I found that the success of finding these points depends on the order of the points.
To solve this problem, I came up with the following ideas:

Since the set of points is traversed when searching for a point on the convex hull, we can filter for a point that lies on the line between the point we just found and the point before it.

Only one if statement is needed to realize this method, which will not increase the time complexity of the algorithm.

```python
    def find_missing_points(self):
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

```
Another problem is that the above algorithm is backward to detect whether there is a missed point between the points already on the convex hull, but ignores the possibility that there is a missed point between the last detected point on the convex hull and the starting point.

To solve this problem, my current solution is to iterate over the set of points after the loop to see if there are any missing points. However, this approach does not seem to be "smart", and better methods still need to be found.

```python
self.j = 0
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
```

1.2 Coding the output function

Since the format of the output.csv should meet the sample, A way to sort the set of points by id number needs to be compiled.

By turning a list of Integers into a set, the values in the list are sorted from smallest to largest.

By using the.index() function, we can find the position of the data in the list and retrieve the corresponding points in points[].

```python
    def output_data(self,output_file_name):
        hull_number_set = set(self.hull_num)
        j = 0
        with open(output_file_name, 'w') as output_data:
            output_data.writelines('id,x,y'+'\n')
            for i in hull_number_set:
                positon = self.hull_num.index(i)
                order = (str(i + 1) + ',' + str(self.hull[positon].get_x()) +
                         ',' + str(self.hull[positon].get_y()))
                output_data.writelines(order + '\n')
```

1.3 Encapsulate functions into the Class ConvexHullGenerator

```python
class ConvexHullGenerator:

    def __init__(self, points, hull, left_num, hull_num, i, j):
        self.points = points
        self.hull = hull
        self.left_num = left_num
        self.hull_num = hull_num
        self.i = i
        self.j = j
    def read_points(self, input_file_name)
    def find_left_point(self)
    def find_missing_points(self)
    def find_convex_hull(self)
    def output_data(self,output_file_name)
```

1.4 Visualize the plot using the Plotter class

Because we made the point coordinates private in the point Class, we need to change the xy call in the Plotter class.

```python
    print('plot polygon and points')
    plotter = Plotter(convex_hull.points, convex_hull.hull, title="Convex Hull Visualization")
    plotter.plot()
```
result:

![img.png](img.png)

### Relevant Commits

629bd3bae051bccbcfc5c4267074bcb3bcbbbbe4 - updating convex_hull.py and add a distance function into point.py
aec426443a5fe641465912971e19f4aec14e8b1d - updating convex_hull.py (adding an output function and wrapping the functions into Class ConvexHullGenerator) adding the output.csv

## Week 5

### Tasks Accomplished This Week

####  Task 4 is completed

1.1 Simplify the code by rewriting the find_left_point and find_missing_points functions

In the previous code, the above two functions exist independently outside the traversal of the last convex hull point. While during the last convex hull point traversal, similar lookup steps are overwritten because of some detail differences.

This week, in order to make the code more readable and concise, I took the approach of redefining the loop variables and parameters and applied these two functions directly to the traversal of the last convex hull point.

```python
        self.hull.append(Point(self.hull[0].get_x(),self.hull[0].get_y()))
        for self.j in range(0, len(self.points)):
            self.find_missing_points()
        self.add_missing_points()
        self.hull.pop()
```

### Relevant Commits

db2f2176f8d1073323d62e1af8d58ea8b3f1bf9b - updating convex_hull.py by adding new functions to checking missing points

## Week 6

### Tasks Accomplished This Week

####  Read the json file

1.1 Using pandas to store the data

In this section, I chose to use function .read_json in pandas to read the itn json file.
The data in the file is stored as a dataframe.
```python
import pandas as pd
json_file = "./Material/itn/solent_itn.json"
json_data = pd.read_json(json_file)
```

1.2 Restore the dataframe into list of list

After checking the organization of the data, I found that the point data is related to each road.
Then I decided to store the points on the same road into a list and store this road list into another one.
```python
    for i in range(len(json_data)):
        if json_data.iloc[i, 0]['coords'] is not None:
            json_line = json_data.iloc[i, 0]['coords']
            print(json_line)
            point_list = []
            json_line_len = len(json_line)
            for j in range(len(json_line)):
                x = json_line[j][0]
                y = json_line[j][1]
                point_list.append(Point(x, y))
                print(point_list[j].get_x(), point_list[j].get_y())
            json_point_list.append(point_list)
```

### Relevant Commits

fc181688d591eb9327ceef04886106886ad1e86f - adding read_json_file function into nearest_itn.py

