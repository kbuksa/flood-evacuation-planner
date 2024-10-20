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