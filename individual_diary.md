# Individual Diary

## Week 1

### Tasks Accomplished This Week

#### 1.1 Create a personal branch

Create a branch on github and connect it to my local branch folder

#### 1.2.Complete the code for Task 1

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
