# Individual Diary

## Week 1

### Tasks Accomplished This Week

#### Created personal branch

I have created my own branch to work on the assignment tasks in my personal environment.

#### Merged personal branch with main to get updated group diary entry

I have pulled the main branch content into my personal branch to keep it up to date and avoid any potential future merge conflicts.

#### Completed Task 1 code

I have been able to complete task 1 of **"User Input/System Output"**.

I decided to work on this in the *main.py* file as this is a minor feature that would seem to always be the first step to run within the program.

The first step ws to get the user entries of an **easting** and **northing** coordinate within the `main()` function.

Afterwards, I decided to create a variable `location_check` which will take the inputs and run it in a newly created function called `boundary_check(entry_easting, entry_northing)`, which takes the parameters of an easting and northing.

With the user entries, I now also require to compare the coordinates to the boundaries set within the assignment description, which requires the coordinates to be between `(430000, 80000)` and `(465000, 95000)`. I have identified that these coordinates are stored in a *tuple* so I wanted to maintain this structure for these coordinates and for all future ones, for ease. Since these boundaries will never change, I decided to store them in a **constant**, to prevent these values from getting accidentally reassigned at any point. As a result I store the coordinates as:

- `BOUNDARY_MIN = (430000, 80000)`
- `BOUNDARY_MAX = (465000, 95000)`

Within the `boundary_check` function, I take the user easting & northing input. I have created a variable `in_box` to store a *boolean* value, initiated as `False`. This variable will be returned with a `True` or `False` depending on if the coordinates are inside or outside the box, respectively. I handle the return at the end of the function which returns `in_box`.

I use an *if statement* to check if the *entered easting* value is between the **MINIMUM and MAXIMUM easting** and the *entered northing* value is between the **MINIMUM and MAXIMUM northing**:

```python
if (BOUNDARY_MIN[0] <= entry_easting <= BOUNDARY_MAX[0]) and (BOUNDARY_MIN[1] <= entry_northing <= BOUNDARY_MAX[1]):
```

If this statement is true, it changes `in_box` to `True` and therefore the function return will be `True`.

Finally, back in the `main()`, I run another for loop to check the outcome of the boundary and output the appropriate message whether the coordinate entry is within the box or outside, using formatted strings to easily print out the coordinate variable values:

```python
    if location_check:
        print(f"The coordinate ({entry_easting},{entry_northing}) is WITHIN the box!")
    else:
        print(f"The coordinate ({entry_easting},{entry_northing}) is OUTSIDE the box!")
```

### Relevant Commits

9a65df757d930e89a159185e842282c9e23651fb - Update README.md to begin group diary.

ef17dee84329af9a25ad230bcc95ea03663036cd - feature: initialising main.py with box boundary constants and setting the main() and boundary_check() functions.

68b85d0903a3667fb3776ec01d460801710f8a88 - feature: Task 1 complete. Takes user easting/northing entries and checks if they are within the boundary. Outputs appropriate message.

737fb4243657a0e533c9838bfbf3620af17f4d17 - fix: changed user input from int() to float() to also accept float entries for coordinates.

## Week 2

### Tasks Accomplished This Week

This week I focused on Task 3 and later updating Task 1 to work correctly with the newly created class system (from task 3), while also cleaning the project code structure to adhere to PEP8 style standards.

#### .gitignore and .gitattributes

At the start of the week (15th Oct... Yes a Tuesday but I count a week from the Tuesday lectures) I wanted to find out how to merge our branches without accidentally merging our individual diaries. I have spent some time trying to create a `.gitignore` and `.gitattribute` files to try and create restrictions when merging from our branches to main and to not include the diary.

#### UserInterface Class

I started working on creating a template for the `UserInterface` class, which will be used throughout the project to handle user inputs and system outputs. I have plans to have this class import the other classes and to use them whenever a user input is required and also handle program outputs (that the user will physically see on screen).

Currently, this class does not have any attributes because it is not designed to create new objects. Instead, it serves as a utility class to be used with other class objects. This can be seen with the Task 1 functions, such as input_location and boundary_check_display, within this class. I have refactored the `input_location` function act as a general method for handling location inputs. I have standardised it so it can be applicable at any stage where the user is required to enter coordinates, not just when their current location is requested. This design choice was made with future scalability in mind, creating a more flexible environment that can easily hold new features or project expansion.

After Yitong completed refactoring the Point class with adding private variables and adding the coordinate in boundary method to Point, I was able to utilise that function within the `boundary_check_display` method in the `UserInterface` class. I would take the parameter `point` which would be the variable that stores the checked Point object and `is_inside_boundary` takes the outcome from the check method. With these parameters, `is_inside_boundary` is the if condition that will output the appropraite message and use `point`'s coordinates to display the coordinates back to the user.

```python
def boundary_check_display(self, point, is_inside_boundary):
        """
        Displays result of the boundary check for Point object
        
        Arguments:
            point (Point object): Point object to be checked
            is_inside_boundary (bool): outcome of point boundary check
        """
        if is_inside_boundary:
            print(f"The coordinate {point} is WITHIN the box!")
        else:
            print(f"The coordinate {point} is OUTSIDE the box!")
```

#### Updating Point class

Once I merged Yitong's Point class, I noticed that the `__repr__` method would no longer work as it was not updated to handle the private variables,`__x` & `__y`, so I updated that and now we can return the point though a single method. With this change I updated the `is_inside_boundary` method of the `UserInterface` class to only call the `__repr__` method of the point instead of using the separate getters.

```python
def __repr__(self):
        """Returns the Point (x, y) in string type."""
        return f"({self.__x}, {self.__y})"
```

#### PEP8 Styling

One of the sections we are marked on in this assignment is on our code styling, in this case we are expected to use PEP8 styling. As a result, I have worked on our newly created classes, `UserInterface` and `Point`. There are many features to consider to adhere to PEP8 that needed fixing in our current code. First step was to add *docstrings* into the classes, explaining both the overall class, initialisers and all the methods. These docstrings would be taken from the previous comments made in place (lesson: commenting is ALWAYS useful!). I would explain the attributes, parameters, and methods used for the class and each method. Additionally, I would set up the ruler guideline in my IDE to show the 79 character limit, symbolising the length all lines of code should be, fixing all lines that are past that limit. I remove certain comments that are unnecessary and add new ones where needed.

Throughout the remainder of the project, I have made sure to inform the team to code with PEP8 styling practices to prevent us from having to go back in the future to fix anything, to allow the project to run smoothly.

Example of PEP8 styling in `UserInterface`:

```python
def input_location(self):
        """
        Ask user to input location (Easting & Northing). 

        Returns: 
            Point(easting, northing) (object).
        """
        # Take Easting & Northing inputs
        easting = float(input("Enter Easting Coordinate: "))
        northing = float(input("Enter Northing Coordinate: "))
        return Point(easting, northing) # Return Point object created
```

#### Refactoring main.py

The final task of the week was to now update the `main()` method in `main.py` to work with the newly created classes. While working on this, I would consider the PEP8 styling as done for the classes. I would greatly reduce the size of `main.py` as it would primarily utilise the classes and get them to work together. I would keep the boundary constants within here to have them used in the coordinate checks. 

I would first set up a `UserInterface` object within the `program_ui` variable. Afterwards I would use its `input_location` method to create a new `Point` object and later have an if statement to only run the check methods if the object exists (was correctly created by the user). This method would successfully use the functions to do the same work a sfrom Task 1 last week, but with the use of clases.

```python
# Import functions
from point import Point
from user_interface import UserInterface

def main():
    """
    Main function of program to utilise class methods and attributes.

    Current features implemented:
    Task 1: Take coordinate input, check if it is within described 
    boundary, output outcome of if coordinates within boundary.

    Task 3: Utilises classes created for various features of system.
    Current classes being - Point, UserInterface.
    """

    # Boundary box coordinates
    BOUNDARY_MIN = (430000, 80000) # Lower left box boundary check
    BOUNDARY_MAX = (465000, 95000) # Upper right box boundary check

    # Initialise UserInterface Class
    program_ui = UserInterface()

    # Store user location
    user_location = program_ui.input_location()

    # Conditions run only if user entered a location
    if user_location:
        # Run bool function to check if point is in boundary
        point_check = user_location.is_in_boundary(BOUNDARY_MIN, BOUNDARY_MAX)

        # Display outcome if coordinates are in/out the boundary
        program_ui.boundary_check_display(user_location, point_check)


if __name__ == "__main__":
    main()
```

### Relevant Commits

86a54b27f2c16414eea0a5ec89bd14cd6cbcaf05 - Update: adding new completions, goals for week 2 and relevant commits into group diary.

7953f09b0ff879cbb3510d0edf6a3d05ac36d10f - fix: removing individual diary from main to make way for fix to prevent individual diaries from being merged from personal branches.

7d6a5d445631dcbb4e32243b55287a5fbf4d5690 - fix: attempting to prevent individual_diary.md merging from personal branches.

dd202799615557ac007191e048822366f4163e3c - Merge branch '24130402': adding the updated main.py code with comments, combining the first group version with my working.

981abe58505579a9c2f548c1c5794026e47ca588 - fix: added \_\_pycache__ to exclude committing class objects created when running program.

829463a40abe0510ca783877dcc1b78cbe9b5ff1 - feature: beginning of creating UI class, adding input_location and created template for boundary_check_display function.

8d2eb138cf7d1d0370179d1cf2c09abd4cdc59fa - feature: creating template for MapVisualiser class.

f55f3a6bdff5455b32cbe64ff8bc789f6d7c601a - Merge branch 'main' into 24130402.

3d4fa0b3a7e62f24446c0d7c6be16fcc9f848ac3 - feature: completed boundary_check_display function using is_in_boundary Point method parameter.

5d0f28e6af717d6e39cca972a6b5fc632d1f3799 - update: Point and UserInterface style updated to follow PEP8 style guidelines.

2c953140d3aa056fad00ad8aee3853f694e3a81a - feature: main.py converted to work with created classes and their methods & attributes. Formatted to adhere to PEP8 style.

## Week 3

### Tasks Accomplished This Week

#### MapVisualiser Update

This week I have returned to working on the `MapVisualiser` class in more detail, focusing on expanding its features to develop working maps. I have begun my attempt at task 5 to make use of the background and elevation rasters, but the final product is still in progress.

I have worked on various features such as expanding the capabilities of the class' `\_\_init__` constructor method by adding required parameters needed by the user, that currently being `base_map` and `elevation_map`, allowing the user to specify what map and elevation they would like to open and display.

Afterwards, I have created two methods to load the background map and the elevation raster to open up using `rasterio` library, where I open the file using `rasterio.open()` and populate the function with the specific file variable (`__base_map` or `__elevation` depending on the map). Once read, I would return the loaded map variable. 

Here is an example of the load_base_map method:

```python
def load_base_map(self):
        """
        Takes the path to the map file and loads it
        
        Following good practice to use `with` to open and handle files
        as taught in lecture, while utilising `rasterio.open()` function
        to customise the approach.
        """
        with rasterio.open(self.__base_map) as bckground:
            print("CRS of this map is: ", bckground.crs)
            load_map = bckground.read(1)
            return load_map
```

The idea with this is to return the map variable to handle the map outside the `MapVisualiser` class, as I want to create the display feature within the `UserInterface`, therefore I will need to return the load option. I have not yet gotten to expanding the `UserInterface` class.

#### Testing MapVisualiser

Currently, I have created a new file `map_visualiser_test.py` to create a small test environment to experiment how to handle the loaded map method. This method successfully creates a new `MapVisualiser` object, taking the map and elevation file paths as its attributes. With these attributes, I can now call the respective load methods to open the maps.

To display the maps, I have currently used `rasterio.plot.show()` with the repsective loaded map, to display said map. In its current form, I am only able to display one map at a time, but this shows that it is possible.

My future plan for this task is to experiment with combining rasterio and matplotlib libraries to create an overlaying map of the background and elevation. I will need to cinsider how I want to align the two rasters so they are on top of each other correctly and to begin setting boundaries to adhere to the numbers given to us within the assignemnt.

### Relevant Commits

66502d0cfbdf2684db877b462d2467fa78306791 - feature: added features to load a base map and elevation based on the given file path.

52b4c1d1b9d129d2b8af53217c9127da40939639 - feature test: created a test for MapVisualiser class to output background and elevation (currently on separate maps).

## Week 4

### Tasks Accomplished This Week

#### MapVisualiser and matplotlib

I have continued to work on the `MapVisualiser` class, attempting to now display both the base map and the elevation raster on the same plot. The reason why I chose to go with matplotlib is due to allowing the combination of images (rasters in this case) and vectors. For this assignment, we will be expected to plot points on maps, so using matplotlib would be most suitable. I initally plotted the rasters without converting projections or transforming the plots, to see how the plot would look.

I also decided to use the Isle of Wight shapefile provided as a reference point for myself. This shapefile offered a good guidance to see where the plot should be to match the boundaries for the coordinates.

I have also noticed that when plotting images (rasters), (0,0) coordinates are situated on ther top left of the plot. To get (0,0) to be in the standard position, bottom left, I would need to invert the y-axis.

#### MapVisualiser plotting

To fix the issue of the map, elevation and shapefile not lining up as I would like, I have decided to analyse the file properties. Upon inspecting all the files, I noticed they share very similar bound extents that they get plotted at. I have learnt that these bounds are automatically utilised when plotted, hence the polygon layer of the Isle being in the correct position.

Meanwhile, image plots in matplotlib get set at the default (0,0) coordinate, and their pre-determined bounds in the file data do not get used automatically. As a result, I was required to return the bounds of the files, like seen in the base map method example:

```python
def load_base_map(self):
        """
        Takes the path to the map file and loads it
        
        Following good practice to use `with` to open and handle files
        as taught in lecture, while utilising `rasterio.open()` function
        to customise the approach.
        """
        with rasterio.open(self.__base_map) as src:
            print("CRS of tiff base map is: ", src.crs)
            transform = src.transform
            print("Transform from TIFF (should reflect .tfw if read):",
                   transform)          
            load_map = src.read(1)
            print("basemap bounds: ", src.bounds)
            base_map_extent = src.bounds  # Get the map extent bounds
            return load_map, base_map_extent
```

With the boundaries of the map and elevation raster now returned, I am able to now manipulate the plots:

```python
# ...

base_map, base_map_bounds = new_map.load_base_map()

# ...

base_plot = ax.imshow(base_map, cmap='gray', 
                          extent=(base_map_bounds[0], base_map_bounds[2],
                                  base_map_bounds[1], base_map_bounds[3]))
```

Setting the extents manually into the plots have now helped me line up the map, elevation and shapefile correctly.

#### Colour bar for elevation plot

Currently, I have added the colour bar to define the various colour gradients, what height (m) it symbolises and how it looks on the map. I decided to add it to be to the right of the map and vertical to avoid cluttering the plot with extra information, away from the x- and y- axis information.

```python
# Add colour bar explaining the elevation levels
    colour_bar = plt.colorbar(elev_plot, ax=ax, orientation='vertical', 
                              shrink=0.5, pad=0.05)
    colour_bar.set_label('Elevation (m)', rotation=270, labelpad=15)
```

### Relevant Commits

163301a65f3be90fef4b68f45a2b70c88a3f07d6 - feature: using matplotlib to plot base map and elevation on same plot. Added isle .shp file to use as reference. Maps require readjusting their plot extent as they are not aligned with shapefile (correct location).

c4d822a50953ecb07d25b0ecfa78c2234635d575 - Feature: lined up the map and elevation layers accoring to their map bounds, overlaying perfectly with each other and with the shapefile.

f9669953cbfc90e96695fe750d1a6ab930d224b0 - Feature: added colour bar to explain the elevation height in metres.

## Week 5

### Tasks Accomplished This Week

#### map_visualiser_test.py code transformed into MapVisualiser method

This week I have worked on converting `map_visualiser_test.py` code to now act as a `MapVisualiser` class method to display a map. I was able to maintain the overall structure of the code when converting it into the method.

When calling the other methods in `MapVisualiser`, I now was able to utilise `self` since the method is calling on another method within the same class.

Additionally, I have reduced the `print()` test code lines within `load_base_map()`, `load_elevation_raster` and `load_shapefile()` methods, so it no longer clutters the terminal prints that actually will be required to be seen for the program to run.

With the remaining code required to set up the plot using the required maps, rasters and vectors, I want to separate that to store it within the `main.py` file.

#### main.py file update to handle MapVisualiser

I now added the functionality of `MapVisualiser` to be handled within the `main()` function. Here I use variables that store the paths to the respective rasters and vectors required for the plot and call on them to create the new `MapVisualiser` object.

I then added the functionality to load the new map from `MapVisualiser` after the user has entered their location (only if their entered location passes all the prerequisites from previous tasks)

### Relevant Commits

a981d1b9af36233a09e60c158b795b40501f6baa - Feature: transformed map_visualiser_test.py code into a MapVisualiser method to plot and display the map.

1678bcb637a94d933489e9e70388454a6a7dd5b8 - Feature: updated main() to now handle MapVisualiser and display the map plots.

## Week 6

### Tasks Accomplished This Week

#### Plotting point on map

This week I have accomplished multiple new features and fixing/updating some also. One of the new features I added was the ability to now plot the user entered point on the created map. This creates a red point on the map visualising the user's entered location on the map and is the top layer.

How I achieved this was by finally making use of the previously created `self.__point_list` within the `MapVisualiser` class. I have imported the `Point` class to make use of its functions as I created a for loop within `display_map()` method to iterate through all the points in the list and grab its x & y coordinates using `Point`'s `get_x()` and `get_y()` getters. Then I plot the coordinates and use `'ro'` to plot it as a red point.

```python
# Plot all markers in self.__point_list as red points
for point in self.__point_list:
    ax.plot(point.get_x(), point.get_y(), 'ro')
```

To use this method, I call the `add_point_to_list(point)`, feeding the parameter the point I want to add to the object's attribute list (in this case the user location Point), wihtin `main.py` `main()`.

Currently, this the user point is the only point handled within the program, therefore it has no distinguishing feature at the moment in the situation where we are ready to now add additional points to the map (such as plotting the highest point in the area).

To tackle this limitation, my next plan is to create a parent class called `Geometry`, which will be the parent class for all vector class types we will need (currently only `Point`). With this, I will have one of the attributes to store the name/label of the specific plot (stored as `self.__name` or `self.__label`). With this, `Point` would then become a child class and I would make it inherit the name/label attribute. This feature will now allow me to now name and distinguish all future vectors that we will be using in the project. 

As a result, I will then have the capability of creating a reliable legend for the plots.

#### Plot 20km x 20km map boundary

The next task was to update the map itself and amend the size of the plot shown to the user. Previously, I would plot the whole map, raster and IoW shapefile to be visible, making the plot extremely large and hard to read.

To tackle this, I developed a method in `MapVisualiser` called `set_map_boundary(user_location)` which takes the user location as a parameter to use its coordinates as a reference point for creating the plot window. This function then goes 10km in each direction (+- 10km in x- and y- axes) and those points now become the plot edges.

Finally, the method returns all the newly created points.

```python
def set_map_boundary(self, user_location):
    # Extract the user point to get coordinates
    x_coord = user_location.get_x()
    y_coord = user_location.get_y()

    # Calculate the 20x20 km boundaries
    min_x = x_coord - 10000  # 10 km left
    max_x = x_coord + 10000  # 10 km right
    min_y = y_coord - 10000  # 10 km downward
    max_y = y_coord + 10000  # 10 km upward

    return min_x, max_x, min_y, max_y
```

The function is utilised in the `display_map(map_boundary)` method as a parameter. This takes the tuple return of all the points and extracts it again into its respective variables.

After plotting all the maps, rasters and points, I then use these coordinates to set the limits of the x- and y- axes of the plot.

```python
# Set plot limits using given boundaries
    ax.set_xlim(min_x, max_x)
    ax.set_ylim(min_y, max_y)
```

When running the program, it creates a plot with the map, raster and IoW shapefile, along with the user point at the centre and the plot boundary being 20km x 20km.

#### Elevation raster buffer 5km window around user point

I have now started to extend the map feature to encompass task 6's features. The current aim was to expand on the `MapVisualiser` features to display the elevation raster only in a radius of 5km around the user point.

The first step was to create a new attribute for `MapVisualiser` called `self.__buffer_radius` to store the constant radius size of 5km (5000 in the program due to having 1000px = 1km).

Within `load_elevation_raster()` I use a tuple variable `buffer_bounds` to store the minimum and maximum x- and y- axes that the buffer should encompass. I am using the user location stores in `self.__point_list` list as the coordinates to reference these bounds:

```python
# Sets the buffer radius
    buffer_bounds = (
        self.__point_list[0].get_x() - self.__buffer_radius,
        self.__point_list[0].get_y() - self.__buffer_radius,
        self.__point_list[0].get_x() + self.__buffer_radius,
        self.__point_list[0].get_y() + self.__buffer_radius,
    )
```

Then, I create create a window using Rasterio's `Window` class, making use of the `buffer_bounds` values to set them as the window's boundaries:

```python
# Set elevation raster bounds to 5km x 5km for buffer
    buffer_window = rasterio.windows.from_bounds(
        left=buffer_bounds[0], bottom=buffer_bounds[1], 
        right=buffer_bounds[2], top=buffer_bounds[3], 
        transform=src.transform
    )
    load_elevation = src.read(1, window=buffer_window)
```

This makes sure that the elevation raster is only loaded at a 5km x 5km plot, with the user location point situated at the centre of the buffer.

I then change the return variable I used for the bounds, to now return the `buffer_bounds` values.

This code currently only created a 5km x 5km window plot, which was a good start but the next step is to convert the window plot to be a 5km radius around the centre point.

#### Creating the 5km elevation raster radius around location point

I now needed to expand on the 5km x 5km window plot of the elevation raster to convert it to be a radius. Since it needs to be a radius, I have found in the matplotlib's documentation that its `patches` sub-module has a class called `Circle` which allows me to create a circle on the plot.

As a result, I used this new circle feature in `display_map()` method, creating a circle with the centre point being the user location stored inside `self.__point_list` and plotting the radius to be `self.__buffer_radius`, finally setting `transform=ax.transData`, which makes sure that the coordinates reference system is the same that is used throughout the plot, to maintain the same distance system used:

```python
# Create a circle patch for clipping & plots using map coords
    circle = Circle((self.__point_list[0].get_x(), 
                        self.__point_list[0].get_y()),
                        radius=self.__buffer_radius,
                        transform=ax.transData)
```
Finally, I take the loaded elevation raster that was plotted and clip it using the circle boundary, only keeping the elevation layer that is inside the set circle.

```python
# Clips the elevation plot to only show within set circle (mask)
elev_plot.set_clip_path(circle)
```

As a result, the elevation layer is now plotted within a 5km radius around the user point, while anything outside that 5km radius only shows the base map.

#### Fixing main branch code which caused errors

During one of our routine merges into the main branch - the group collaboration branch - we have encountered some errors due to some merge conflict errors.

The issues occurred within the main branch's `main.py` and `orientation_checker.py` files.

In `main.py` `main()` function, I had to re order the code which makes use of the `OrientationChecker` and `UserInterface` methods. There were lines of code that utilise the `UserInterface`'s `input_triplet_points()` method, however it was called before the actual `Userinterface` object was created. To fix this, I moved the line to run after `program_ui` object's creation.

Additionally, there was a duplicate creation of the `program_ui` object code, so I deleted one to only keep 1 object.

Finally, there was an error when running this code in `main()`:

```python
# Obtain the orientation result
    orientation_result = orientation_checker.orientation_type(p, q, r)
```

The error was inside the `OrientationChecker` class, where the method `orientation_type()` did not take any parameters while inside `main()` 3 arguments were given (p, q, r). The fix was simple and I added the 3 missing arguments inot the method.

Finally, I did minor fixes of the code styling to adhere to PEP8 python styling.

### Relevant Commits

9d94d8cccc4ff9c381af7ca611af9a7dba063920 - Feature: utilised user input to store it in MapVisualiser object and load it onto map.

6f625bd11edf760eeb45ebd2e488007e7f3b2224 - Fix: added function to plot a 20km x 20km map with the user point in the centre.

6346922a6e4c5d10eb74ec20d3df280941a9fff5 - feature TODO: converted the raster data to open up in a 5x5 km window (currently not a circular buffer; to work on).

f3091083de279b4580728962bd40fb85ba505531 - Feature: Updated the raster to now be shown as a circle radius around point. Used Matplotlib.patches Circle to plot the radius circle and clip the raster to the circle.

04992f839ac512bd0c19ac7b6ebd0d2c90b03c0a (main branch) - Fix: corrected merge mistakes. added correct parameters to orientationChecker. re-ordered code in main.py so that it runs in correct order (initialising classes before calling class methods).

6477017ac9d4729efadb90a179c070e07b715420 (main branch) - Merge branch '24130402' - Resolved conflicts in main(). Added updated map plot with user location and raster radius, along with new 20x20 km map plot.

## Week 7

### Tasks Accomplished This Week

#### Geometry Class creation

One task I have tackled was to create a `Geometry` class that will act as a parent class to all present and future vector type classes for this project (currently `Point` class).

Within this class, I have added an attribute called `self.__label` which would store the tag for the specific vector object. In this scenario, I created this so that I can use this to name the vector objects and then display a legend to clearly describe each map object.

I have created a simlpe function `get_label()` to return the label:

```python
def get_label(self):
    return self.__label
```

#### Point class inherits from Geometry

With `Geometry` created, I then converted the `Point` class to now be a child of `Geometry`:

```python
class Point(Geometry):

    # Point class code...
```

With this, I now can handle the `label` attribute through inheritance:

```python
def __init__(self, label, x, y):
    super().__init__(label) 
    # Point class code...
```

With this, I can now add the required labels which I will then handle in the creation of a legend for the map.

#### Displaying a legend

Now that I have the `label` functionality from `Point`, I can now set a label string to store in the label. Currently, I am using this when I am creating the user location `Point` object, adding `"User Location"` as the label within `UserInterface` user location creation function.

Afterwards, when I am handling the points objects to plot on the map, I can now use `get_label()` method to grab the appropriate label of each point and using `plt.legend()` to display the legend.

This now allows me to plot the user location and correctly show the legend linked to said point.

### Relevant Commits

8e74744b57bb631c132ab898a2ce2c8161af7bec - Feature: Created Geometry parent class and gave Point inheritance. Geometry used to give label names to all future vector objects.

f1b96876b66975f0fb7f54d32408aefb24fd2902 - Feature: added user location label to user location Point object.

14dadb9730db914448964b74025e7a09229f327c - Feature: added user location label to plot using Point object methods. Added legend to plot.

## Week 8

### Tasks Accomplished This Week

#### Ray Casting Algorithm experiment

This week I have decided to try focus on creating additional features outside of the project tasks to secure a couple creative marks. For this, I have decided to create the Ray-Cating Algorithm, taking inspiration from lecture 5 of the module. I have created a separate file to create an environment to test the algorithm on our resources.

My plan was to utilise the Isle of Wight shapefile supplied to be the polygon to test the algorithm on. In this file, I wanted to test both the terminal output of the program and include a visual representation of the algorithm. I wanted to create the visualisation to be simple and easy to understand, hence why I am only using the shapefile and not including the basemap. I decide to colour the outline of the polygon black to easily distinguish its boundary and fill the interior light green to symbolise the land:

```python
# Overlay the shapefile 
shape_data.plot(ax=ax, edgecolor="black", 
                facecolor="lightgreen", linewidth=1)
```

I load the Isle of Wight shapefile in a similar way I load it within the `MapVisualiser` method.

When I started working with the shapefile, I noticed that it was a MultiPolygon data type, so to be able to manipulate it, I had to separate each polygon from the multipolygon and analyse it separately. To do so, I firstly made a list to store all record polygons from the shapefile, in case there are multiple records in the dataframe:

```python
shape_data = gpd.read_file(shapefile_iow)

# Create list to store all polygon records in shapefile
all_polygons = []

# Add each polygon geometry record into list
for polygon in shape_data.geometry:
    all_polygons.append(polygon)
```

I would then make a function `polygon_handling()` which takes the x- and y- coordinates of the point tested, along with the `all_polygons` list. This function would then take each record in `all_polygon` and loop over it, for each polygon, i then check if the record is a "MultiPolygon" and if it is, I create another loop to check for each geometry in the "MultiPolygon", I run the ray casting algorithm. 

The code for the `polygon_handling()` function is below:

```python
def polygon_handling(point_x, point_y, polygon_list):

    # Cycle through all records in list
    for polygon in polygon_list:
        # Check if the polygon is a MultiPolygon
        if polygon.geom_type == "MultiPolygon":
            # Splits MultiPolygon into respective polygons
            for single_polygon in polygon.geoms:
                # Handles ray casting algorithm for separate polygon
                if rey_casting_algorithm(point_x, point_y, single_polygon):
                    return True
            return False
        
        # If polygon given is not a MultiPolygon
        return rey_casting_algorithm(point_x, point_y, polygon)
```

For the `rey_casting_algorithm()` I take the same x- and y- coordinates and the single polygon that was extracted from the `polygon_handling()` code.

`rey_casting_algorithm()` is the function that I created using our lecture material as inspiration. I first initialise a counter for checking how many times the ray intersects the polygon. I then split up the polygon into a list of its points.

Using that list, I create a for loop to go over each point in the polygon, where I use the coordinates of the current polygon point and also look at the next point, storing their coordinates in variables. I will be using these two points to create a line to check if the ray intercepts it. 

Since a polygon is created where the coordinates of the last point in the list (`polygon_points[-1]`) join back with the first coordinate (`polygon_points[0]`), I make a check that if the current point analysed in the loop is the last point, the second point will be the first point in the list:

```python
# For each point in polygon
    for i in range(len(polygon_points)):
        # Get the (x,y) of current and next point.
        # Coordinates used to make line for intersection check
        # with point ray
        px1, py1 = polygon_points[i]

        # checks if it is at last point to loop back to first point
        if i == (len(polygon_points) - 1):
            px2, py2 = polygon_points[0]
        else: # If not at last point of coordinates, proceed to next coord
            px2, py2 = polygon_points[i+1]
        
        # Continuing code...
```

Afterwards I have condition to check if the ray's y value is within the range of the line created from the polygon points, and that the polygon's y values are not the same (that means the polygon line is at the same gradient as the ray):

```python
# check if the ray is crossing vertices of polygon
if (py1 < point_y) != (py2 < point_y):
```

If this condition passes, it then runs the `x_intercept()` function to find the x- value of the intercept between the ray and the polygon line. This function takes the 2 polygon coordinates and the y value of the ray.

```python
def x_intercept(point_y, px1, py1, px2, py2):
    # calculation for the x intercept
    return ((point_y - py1) / (py2 - py1)) * (px2 - px1) + px1
```

I use the result of this function in my next condition to check if the x-intercept value is greater than the point's x value, checking if the point is to the right of the intercept (as I am running the ray going to the right, from the point), and if so, increment the count:

```python
# check if the intercept is right of point
if point_x < x_intersect:
    # Counter incremented
    intersect_count += 1
```

At the end of the loop, I return a boolean:

```python
# Return boolean of check if odd number of intersections
return intersect_count % 2 == 1
```

#### Converting the Ray Casting file into class methods to use in main project

The ray casting algorithm works well inside its closed environment, but to make it work with the project files, I need to integrate it into the class files we use and update the main program to collaborate with the new functions and find if the entered user point is inside the Isle polygon

`MapVisualiser` Class:

- Added a new attributes to hold all the polygons in a list - `self.__all_polygons` and another to hold the loaded shapefile `self.__loaded_shapefile`;
- Added into the `load_shapefile()` function the for loop to add all polygon geometry records into the list `self.__all_polygons`;
- Added the `polygon_handling()`, `rey_casting_algorithm()` and `x_intercept()` functions into the class;
- Added new function `is_point_in_shapefile()` to take the user point, to run the ray casting functions and return the result of the algorithm.

`UserInterface` Class:

- Added a `within_shapefile_check() to return a terminal result if the user point is within the Isle of Wight.

`main.py` file:
Running the created functions to check if the point is inside the isle's polygon and return the `UserInterface` output.

As a result, this new feature now checks if the point is inside the polygon, after checking if it is within the set box boundary. The result is printed into the terminal to share the results, along with the number of intersections of ray with the polygon as a visual confirmation of the expected algorithm output. If the point is outside the polygon, the program ends.

#### Merged ray casting algorithm to main and fixed program styling

With the ray casting algorithm now complete, I now merge my new changes into the main branch, to integrate it with the remainder of the programs. I had to make minor tweaks as there were several issues with the variables holding the material files used not being standardised in accordance to the GitHub file structure. Additionally, there were issues with a previous merge done by another team member causing errors and bugs due to the code structure being incorrect.

After fixing the issues and resolving merge conflicts, the ray casting algorithm was now added!

Additionally, I went through the project to correct any styling that does nto adhere to PEP8 Styling.

### Relevant Commits

- e187bc72cf9b3dc8fd6a78cec2072d025d5c1dd3 - Test feature: testing visual implementation of a ray casting algorithm.
- d47e3c171bf906963a7061e9edb42638ef12ec64 - Feature TODO: Added ray tracing algorithm early concept. Handles multi polygon vectors. Currently does not pass the outside use case.
- 679925452ce3e3c8afd00ef24266a8d5b5d35cf1 - Feature test: working ray casting algorithm to cast ray to right side. Using print statements to test the count of intersects & what approx coordinates the intersect occurs.
- e89e87d5aff27e648496b75410d46fa09ca2b5c7 - Feature: removed extensive print statements, kept important ones. Added user location entry for testing any coordinates.
- 2419e51129a538bf101916e7c422a344b2721012 - Feature: created ray casting algorithm to only show the user point and draw the ray on plot.
- fbc31a9778b3e65a1216ca6bd5afc510b59e967f - Feature: added ray casting algorithm functionalities into the main project program.
- ec7dd3cdec5e5ff3bd0ff793d95ed91884e0953e - Merge branch '24130402': Added Ray casting Algorithm; separate test file for confirmation and the working code implemented into main project.
- 96cded71f82102fb5fa7f3be9ef6975b01aa9cb5 - Fix: Changed file variables to work for all users - common file pathing. Cleaned code to adhere to PEP8 Style.
- 8a331617bb9a23f2daed22396d38d2d235cae845 - Styling Fix: Updated various project files to adhere to PEP8 Style character limit for each line. TODO: complete good docstring practice for all methods & standardise syntax use throughout the program.

## Week 9

### Tasks Accomplished This Week

#### Attempt at Task 7 to get the nearest ITN nodes to user and highest points

This week I decided to attempt task 7 and find the closest road nodes to a created point. I wanted to experiment with this in an isolated environment. There were two ways I could approach this task, one was to use the json file supplied in the `ITN` folder, and the latter being using the road links and nodes shapefiles in the `roads` folder. I have decided to use the shapefiles, as this would allow me to easily visualise the road nodes and links on a map. 

Since the road networks and nodes are both shapefiles, I can easily load the data with Geopandas, which would allow me to then use a series of manual print tests to identify what columns are in the table and how the data for each record is handled. The next step was to visualise the data to see how it looks and where it is, so I plotted it in matplotlib to see how it lines up with the Isle of Wight polygon.

The next step was to begin working with the rtree package to place all the data in the nodes table into an rtree `Index` so I can then successfully use the nearest neighbour method for identifying the nearest node to a created point (user point in this scenario). To place the road node records into the `Index`, I required to use a for loop to go through each record:

```python
# Iterate over all records in road nodes dataframe
for n, point in iow_road_nodes.iterrows():
    # Get the x and y coords from geometry column
    x, y = point.geometry.x, point.geometry.y

    # Insert into index
    idx.insert(n, (x, y, x, y), point)
```

I followed closely to the lecture example given when we learnt about rtrees. The difference here is since I am working with a Geopandas dataframe I need to use its unique method of iterating through each row of the table - `iterrows()` (function's child class is from Pandas, which is also viable in Geopandas). For each row, I would extract the x- and y- values from the geometry column and then use it to insert the point, setting each index point with the n variable.

This now populates the `Index` with each node, which allows me to go onto the next step, finding the nearest node to the user point. To complete this, I first created a test user point by hard coding it in this case `user_point = (459619, 88800)` would be the test. I will then use `user_point` as the query argument in the `nearest()` method of Index and set the number of nearest to be found to be 1, as I only want the single nearest point.

Initially, I set the objects as True, like in the lecture example. However after reading the documentation for it, this would return the nearest node in class form, which I found difficult to extract and get the coordinates to plot on the map. I then decided to set the objects parameter to `'raw'`, allowing the data to be return in its original form, how that record was in the Geopandas dataframe. To extract the specific data I needed, I made the nearest node variable to return in list form and to get only the first record, as there is only one item which is the one nearest node:

```python
nearest_node = list(idx.nearest(user_point, 1, objects='raw'))[0]
```

With this, I could now extract the different values from their column data:

```python
# Grab all the variables of the node
nearest_node_fid = nearest_node['fid']
nearest_node_descriptiv = nearest_node['descriptiv']
nearest_node_geometry = nearest_node['geometry']

# Separate the x- and y- values to use for plotting
nearest_node_x = nearest_node_geometry.x
nearest_node_y = nearest_node_geometry.y
```

Using `nearest_node_x` and `nearest_node_y`, I could now plot the nearest node to the user point on the map.

#### Repeating the nearest node process for highest point and converting task to functions

I would repeat the process of finding the nearest node from the same `Index` but I would set the query as a artificially created highest point variable, also plotting those points on a map to visualise the result.

Since I am repeating the functionality of getting the nearest node and its coordinates, I have decided to create a function to complete that task for me, for simplicity:

```python
def nearest_node_to_point(query_point, idx):
    """
    Use given query_point to find & return nearest node coordinates
    
    Extracts the geometry to grab the x- and y- values of the node.
    Returns x and y of node.
    """
    nearest_node = list(idx.nearest(query_point, 1, objects='raw'))[0]

    # Grab all the variables of the node
    nearest_node_fid = nearest_node['fid']
    nearest_node_descriptiv = nearest_node['descriptiv']
    nearest_node_geometry = nearest_node['geometry']

    # Separate the x- and y- values to use for plotting
    nearest_node_x = nearest_node_geometry.x
    nearest_node_y = nearest_node_geometry.y
    
    # Returns node coordinates
    return nearest_node_x, nearest_node_y
```

This function will do the same process as earlier, but allow it to be reused by giving the `Index` and query point as parameters to the function. This allows me to reuse this series of code to complete a nearest node search for however many points. It will also allow for an easier integration into the main project program, as the majority of the work is done within the function that can be transitioned into a class's method.

To help with future integration of the code into future classes, I also decided to make a function that inserts a selected file's data into a selected `Index`:

```python
def node_index_insertion(idx, node_file):
    # Iterate over all records in road nodes dataframe
    for n, point in node_file.iterrows():
        # Get the x and y coords from geometry column
        x, y = point.geometry.x, point.geometry.y

        # Insert into index
        idx.insert(n, (x, y, x, y), point)
```

### Relevant Commits

- 4b277f1d4a0916f2174f14d200527a46d77cbc7c - New Feature: experimenting with node and link shapefiles from road to begin ITN analysis.
- 13a119cde7a0f369ebd2cae1961eee4215004c12 - Feature progress: Managed to place all road nodes into rtree index and find a nearest point object. TODO: extract data about node to identify which one it is.
- 7b5352c34631dd093a1a6518a6444e322a3ac1ca - Feature: extracted information about nearest to point and plotted it on the map.
- 20a99b60d67a643d39403b06cd74572e329151f7 - Feature: plotted a fake test highest point coordinate and find its highest node to start working on Dijkstras shortest pathing.
- 603a9c97f550a7d466b9519871cfd126e6c758a7 - Feature: converted repeating code to work in function to create resuable functions. Preparing to integrate work into main program.

## Holiday Season

### Tasks Accomplished

#### Highest point identification fix

When testing the program to check if it works on various coordinates, I noticed that sometimes the highest points would be plotted outside of the elevation radius. I have found out that how the elevation masking was done was not entirely correct, as it would be done in a 5km x 5km window and not a 5km buffer around the point.

To add further to issues, I found that the program was not optimised properly as when finding the highest point it would require reloading the elevation raster multiple times, causing the program to be slow.

To fix the issue of incorrect masking, I was required to load the data using a set of conditions to achieve the right masking, using the buffer radius set (5km) and the user coordinates, to only load elevation if it was within that distance. Once I had the masked elevation loaded, I would save the elevation information and transformation data in `MapVisualiser` attributes `self.__masked_elevation` and `self.__masked_transform`.

```python
# Sets the buffer to be 10kmx10km
        buffer_bounds = (
            self.__point_list[0].get_x() - self.__buffer_radius*2,
            self.__point_list[0].get_y() - self.__buffer_radius*2,
            self.__point_list[0].get_x() + self.__buffer_radius*2,
            self.__point_list[0].get_y() + self.__buffer_radius*2,
        )

         # Create a circular buffer geometry using Shaply
        user_point = shp_point(self.__point_list[0].get_x(), 
                               self.__point_list[0].get_y())
        buffer_radius = user_point.buffer(self.__buffer_radius)
        
        with rasterio.open(self.__elevation) as elev:
            # Set elevation raster bounds to 10km x 10km for initial buffer
            buffer_window = rasterio.windows.from_bounds(
                left=buffer_bounds[0], bottom=buffer_bounds[1],
                right=buffer_bounds[2], top=buffer_bounds[3],
                transform=elev.transform)
            
            # Read raster data within window bounds
            self.unmasked_elevation = elev.read(1, window=buffer_window)
            self.unmasked_transform = rasterio.windows.transform(buffer_window,
                                                          elev.transform)
            # Mask the raster with the circular buffer of 5km
            masked_elev, transform = mask(elev, 
                                          [mapping(buffer_radius)], 
                                          crop=True)
            masked_elev = masked_elev[0]
            
            # Store loaded elevation and transform in attributes
            self.__masked_elevation = masked_elev
            self.__masked_transform = transform
```

Then, I could now update and optimise the highest point methods to use the already loaded data. Here is an example of how it was done in `highest_point_in_radius`.

```python
def highest_point_in_radius(self):
    highest_elevation = np.max(self.__masked_elevation)
    row, col = np.unravel_index(np.argmax(self.__masked_elevation), 
                                        self.__masked_elevation.shape)
    
    # Convert indices to coordinates
    highest_easting, highest_northing = rasterio.transform.xy \
        (self.__masked_transform, row, col)
    highest_point_coords = (highest_easting, 
                            highest_northing)
    
    return highest_elevation, highest_point_coords
```

When plotting the raw elevation file as it is, it would still be in a 5km x 5km box, but the data within the radius of the user point would actually be with a value. To remove the excess of the elevation data, I would make use once again of the `Circle` built in class from Matplotlib and using the masked transform values for the bounds of the circle:

```python
# Get the exact bounds of the masked elevation data
elevation_bounds = rasterio.transform.array_bounds(
    height=self.__masked_elevation.shape[0],
    width=self.__masked_elevation.shape[1],
    transform=self.__masked_transform)

# Create a circle patch for clipping & plots using map coords
circle = Circle((self.__point_list[0].get_x(),
                    self.__point_list[0].get_y()),
                radius=self.__buffer_radius,
                transform=ax.transData)

# Overlay the elevation raster with transparency
elev_plot = ax.imshow(self.__masked_elevation, 
                        cmap='terrain', alpha=0.6,
                        extent=(elevation_bounds[0],
                                elevation_bounds[2],
                                elevation_bounds[1],
                                elevation_bounds[3]))
```

This would now correctly plot the elevation, optimise loading times in the program and successfully find points within the radius.

#### Route Planner

##### ITN Nearest Nodes

As a team we had various files which all experimented with ITN nodes, `RTrees` and `NetworkX` to try and accomplish tasks 7 and 8. However, all these prior files (such as my `ITN_test.py`) only worked in their contained environment. To make progress in the project, I have taken initiative to create a class called `RoutePlanner` which would act as the class to take care of working with `Rtree` and `NetworkX` libraries. In its complete state, this class would make use of the node and link shapefiles supplied, the elevation data and the ITN json.

Initially, this class took the methods created in the `ITN_test.py` file to put all nodes into an index and use a point as the query to find the nearest node. `RoutePlanner` would take the user point as its only parameter and extract the coordinates of the point to be used in the query and find the nearest node. The found node's coordinates would be returned and then used in the main program to create a new `Point` object to be able to map out the node point. This method was standardised to be used for whatever `Point` object was given as a query.

The created nodes would then be appended into the point list in `MapVisualiser` to be then plotted.

##### Shortest Path

Task 8 was already tackled by Azra when working on the alternative route mapping in her isolated environment of `multiple_routes_display.py` and her approach was very good and she allowed me to use some of her logic to tackle the official task 8 working in `RoutePlanner`.

The `create_graph` method was taken to create the `NetworkX` graph to use for finding the shortest path and `calculate_weight` was used to create weights for each edge to work with Naismith's rule. To make use the remaining methods from `multiple_routes_display.py`, I would be able to implement these methods to work within `main.py`:

```python
def update_weights(self):
        for edge in self.graph.edges:
            weight = self.calculate_weight(edge)
            self.graph.edges[edge]['weight'] = weight
    
    def get_route(self, start_node, end_node):
        self.update_weights()
        route = nx.shortest_path(self.graph, source = start_node, 
                                 target = end_node, weight = 'weight')
        return route
```

This would allow me to enter the start and end nodes from the user and highest points to find the fastest route between them. Using the return from `get_route`, I would then set the `route` attribute in `MapVisualiser` to take the valeus from the shortest path calculation and store it in a list:

```python
def set_route(self, route, graph):
    """Add route to connect the user and highest points"""
    route_coords = []
    for node in route:
        coords = graph.nodes[node]['coords']
        route_coords.append(coords)
    self.__route_line = route_coords
```

This list would then be used to plot a line between the nodes to plot the actual shortest path on the map:

```python
# Plot route if it exists
if self.__route_line:
    route_coords = np.array(self.__route_line)
    ax.plot(route_coords[:, 0], route_coords[:, 1], 
            color='blue', label='Shortest Route')
```

Although the program would not have proper weighting, it would still manage to map the shortest path between the start and end node.

After working for a while with the original method, I realised that no matter what, the elevation would not be read and would end up being 0. Therefore I would create the `get_elevation_at_point` to actually get the elevation of the start and end node to use for calculating the weight of the edge. However, with how the program was implemented this would require the elevation raster to be loaded with every method call, causing the program to run for an unacceptable amount of time.

To tackle the constant need to load the elevation raster multiple times (across both `MapVisualiser` and `RoutePlanner`), I would optimise the code in `MapVisualiser` to load the raster data. I would first load the data in a 10km x 10km window and save the elevation and transform data into attributes `self.unmasked_elevation` and `self.unmasked_transform`.

```python
def load_elevation_raster(self):
    # Sets the buffer to be 10kmx10km
    buffer_bounds = (
        self.__point_list[0].get_x() - self.__buffer_radius*2,
        self.__point_list[0].get_y() - self.__buffer_radius*2,
        self.__point_list[0].get_x() + self.__buffer_radius*2,
        self.__point_list[0].get_y() + self.__buffer_radius*2,
    )

        # Create a circular buffer geometry using Shaply
    user_point = shp_point(self.__point_list[0].get_x(), 
                            self.__point_list[0].get_y())
    buffer_radius = user_point.buffer(self.__buffer_radius)
    
    with rasterio.open(self.__elevation) as elev:
        # Set elevation raster bounds to 10km x 10km for initial buffer
        buffer_window = rasterio.windows.from_bounds(
            left=buffer_bounds[0], bottom=buffer_bounds[1],
            right=buffer_bounds[2], top=buffer_bounds[3],
            transform=elev.transform)
        
        # Read raster data within window bounds
        self.unmasked_elevation = elev.read(1, window=buffer_window)
        self.unmasked_transform = rasterio.windows.transform(buffer_window,
                                                        elev.transform)
        # Mask the raster with the circular buffer of 5km
        masked_elev, transform = mask(elev, 
                                        [mapping(buffer_radius)], 
                                        crop=True)
        masked_elev = masked_elev[0]
        
        # Store loaded elevation and transform in attributes
        self.__masked_elevation = masked_elev
        self.__masked_transform = transform
```

These attributes would be stored in a variable in main:

```python
unmasked_elev_data = (map_visualiser.unmasked_elevation, 
                        map_visualiser.unmasked_transform)
```

And `unmasked_elev_data` would be used as one of the parameters for the `RoutePlanner` object attribute creation, stored as:

```python
# Elevation data before masking
self.__elevation_data = elevation_data[0]
self.__elevation_transform = elevation_data[1]
```

And now could be used constantly without needing to be reloaded (only loaded once throughout the whole program).

With this, I could now update the `get_elevation_at_point` method to make use of the elevation raster for quick identification of heights for each node.

```python
def get_elevation_at_point(self, coords):
    """Get the elevation of the given coordinates."""
    # ChatGPT used to invert the transformation matrix
    # Convert coordinates to row, col to search in elevation array
    row, col = rasterio.transform.rowcol(self.__elevation_transform, 
                                            coords[0], coords[1])

    # Check if the row, col are within raster bounds
    if (0 <= row < self.__elevation_data.shape[0]) and \
        (0 <= col < self.__elevation_data.shape[1]):
        return self.__elevation_data[row, col]
    else:
        return 0  # Default elevation if out of bounds
```

I could now update `calculate_weight` to use the `get_elevation_at_point`:

```python
def calculate_weight(self, edge, speed_kmh=5):
    """
    Calculate weight of edges using Naismith's rule.
    """
    speed_mps = speed_kmh * 1000/3600
    # Converted speed from km/h to mps for ease of formulation
    # Used ChatGPT for assistance on code design of Naismith's Rule
    start_node, end_node = edge

    # Get the elevation of the start and end coordinates of edge
    start_coords = self.graph.nodes[start_node]['coords']
    end_coords = self.graph.nodes[end_node]['coords']
    start_elevation = self.get_elevation_at_point(start_coords)
    end_elevation = self.get_elevation_at_point(end_coords)
    
    # Get length of edge
    length = self.graph.edges[start_node, end_node]['length']

    # Accepts only positive elevation change
    ascent = max(0, end_elevation - start_elevation)

    #Calculate the time using Naismith's Rule
    time = (length/speed_mps) + (ascent/10) * 60

    return time
```

This would now allow the graph to find the shortest path while taking into consideration the weighting using Naismith's rule.

##### Plotting Road Link LineStrings

Although the routes were now plotting correctly, the lines were only made by connecting the nodes and not showing the actual road lines. To achieve this, I changed `get_route` method which would store in a list the data of each fid (and its subsequent data) traversed in the shortest path. This list would be returned and then appended into the `route_fids` list to have a series of nested lists for each route found (total 2: highest point and alternative highest point).

```python
def get_route(self, start_node, end_node):
    self.update_weights()
    route = nx.shortest_path(self.graph, source = start_node, 
                                target = end_node, weight = 'weight')
    
    # Get the actual road edges
    route_fids = []
    for i in range(len(route) - 1):
        start_coord = route[i]
        end_coord = route[i+1]

        # Get the edge data
        edge_data = self.graph.edges[start_coord, end_coord]
        fid = self.__road_links[edge_data['fid']]
        # Concat the road coords to the path coords list
        route_fids.append(fid)
    
    return route_fids
```

```python
def set_route(self, route):
    """Add route to connect the user and highest points"""
    self.__route_fids.append(route)
```

This list would then be used to loop over each route and then loop further to get each route's LineString coordinates to plot on the map.

```python
# Style options to give the 2 routes
route_styling = [['blue', 'highest point'], 
                    ['magenta', 'alt highest point']]

for i, route in enumerate(self.__route_fids):
    # Chat GPT used to help in plotting the route using the road links
    # And for setting label only once
    colour, label = route_styling[i]

    for line in route:
        coords = line['coords']
        route_line = LineString(coords)
        x, y = route_line.xy

        # Set label only once
        ax.plot(x, y, color=colour, 
                label=f'Shortest route:\n{label}' if 
                f'Shortest route:\n{label}' not in 
                [line.get_label() for line in ax.lines] else None)
```

This would now allow us to plot both of the routes to each point nodes and also plot the true road paths.

#### Point and Geometry update

To make the map more aesthetic, I wanted to make use of specific colours of choice for each vector plot. To help with that, I decided to add a `colour` attribute to `Geometry` to allow storing a string variable which would be a colour name. I would also create a getter to actually return the value:

```python
def get_colour(self):
    return self.__colour
```

By storing the colour strings with the points, I can optimise the process of plotting the points on the map by using getters from the `Point` objects as the plot's parameters:

```python
for point in enumerate(self.__point_list):
    ax.plot(point.get_x(), point.get_y(),
            'o', label=point.get_label(), color=point.get_colour())
```

#### North arrow and scale bar

The final touch needed to the program was to add a scale bar and north arrow to the map to make it a proper map. To accomplish this, I would use a series of Matplotlib tools. For the north arrow, I would use the `annotate` function to add a north arrow using `arrowprops` parameter. I would position it on the top left.

For the scalebar, I would use matplotlib's `AnchoredSizeBar` class to add a scalebar and make it a 2km scalebar distance (2 grids length worth in terms of the map). I would position the scalebar on the bottom right.

### Relevant Commits

- cbde351e92e73b6bf27a6b7484f6ed07ae8b4b5b - Feature: implemented RoutePlanner class to identify nearest ITN node from coordinates. Integrated with main program.
- d5661c47f3d57490dd68570fbffd11708df3f7a6 - Feature: integrated node plotting on map.
- 4d5a4be7efc99d5393b538ec529beea7c1c75b72 - Integration: Integrated loading elevation data and graph creation methods from multiple_routes_display.py to use in the project environment RoutePlanner class.
- 59383b27b73e14917ac066f6d1395026ff1c13ff - Feature: able to draw the shortest path between user point and highest point nodes. NOTE: does not take into account elevation difference.
- 9892f568bd8dc8a7bdbb02a37e68dcc042e25a81 - Implementation: attempting to add elevation values to nodes but they do not yet load. Program currently displays shortest path between nodes.
- 772758b69a2e25a2dac3bab45f9ffa571f19a0ef - FIX: highest point search (and alternative highest) now correctly searches within 5km buffer from user point.
- 439eea48d08185bb9086e8bced95e39844fe22bd - Feature: added north arrow to map.
- 0bf7f6f6e8454c284725cb86bc7d8d2b1730f320 - Feature: Added scale bar to map.
- 97e3d827a9c3df36a97f0f5239e847e70c31223b - Optimisation: optimised loading elevation data to be done once. Optimised highest and alt highest points identification.
- f990308ffab4cacdc81477808668e516c64b8dcc - Feature & optimisation: Use loaded elevation data from MapVisualiser for faster performance. Get route now returns the values of fid to get the route between nodes of fastest path.
- 2ffee6e50f0f02f07c843b27aa672a63d3507da9 - Feature: added node and route to alternative highest point node.
- 56badba61848548abbe2cf9340814de4e4731f79 - Feature: added attribute to determine what the point's colour will be.