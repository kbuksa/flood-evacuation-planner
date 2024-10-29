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

