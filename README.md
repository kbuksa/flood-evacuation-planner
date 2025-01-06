[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/J3lHgkjq)

# Group Assignment

## Week 1

### Tasks Accomplished This Week

- We have successfully met up as a team to discuss the plan for this upcoming assignment and to get to know one another.
- Planned ahead for the upcoming tasks, what approaches will be needed, and what programming topics we will need to cover to complete said tasks.
- Discussed potential solutions and ideas we would like to implement for certain sections of the assignment.
- We brainstormed ideas for what we can do to gain extra creativity marks.
- Everyone on the team has created a working branch to work on their individual sections of the coursework during this assignment, named after our respective Student Numbers.
- All members of the team have done an attempt on task 1 to understand how GitHub and programming works in a team.
- Successfully merged the first version of task 1 to get the user coordinates and identify if the given coordinates are accepted within the box boundary.

### Goals for Next Week

- Complete at the minimum task 1 as a team to learn how to cooperate on GitHub. (COMPLETE)
- Find an optimal solution to the tasks.
- Taking the initial task 1 code to refactor and explain the workflow in more detail by merging the best pieces of code from different people together into one complete product.
- Complete task 2 - triplet orientation (COMPLETE).
- Begin working on creating respective classes required for the project.
- Attempt to actively distribute future tasks between the team.

### Relevant Commits

#### 24130402 Branch

- ef17dee84329af9a25ad230bcc95ea03663036cd - feature: initialising main.py with box boundary constants and setting the main() and boundary_check() functions.
- 68b85d0903a3667fb3776ec01d460801710f8a88 - feature: Task 1 complete. Takes user easting/northing entries and checks if they are within the boundary. Outputs appropriate message.
- 68b85d0903a3667fb3776ec01d460801710f8a88 - fix: changed user input from int() to float() to also accept float entries for coordinates.
- 146d084586211b05fdfcbcece2aeabe666309666 - Merge branch 'main' of https://github.com/CEGE0096/assignment-team-gecko into 24130402.
  - Completing merge conflicts with main branch and personal branch to combine branch solution with main branch solution.

#### 24169591---azra Branch
3f5daa520178e54f427a4239e1eda1e049cb1b18 update: Week 1 Individual Diary.
- 874ba241876db09a9b18d620398458b28b8a0585 feat: set up def main on main.py.
- 8a124c495695e78986c6b0b85a5815c190e2a76c feat: added location point check.
- 213ad3fe8fd673ad7704222531d428ac5a6bcd4a style: remove empty line.
- 8292b666e8ad5619642eab49f950e687c35fd0e1 update: completed week 1 Individual 
  Diary.
- 479e531001c45be2a82a7c656f46bb168d7ec1ae refactor: redesigned the code. 
  I gave the range of x and y values together in one if statement so that the 
  users should read one output instead of 2 initial messages if the point lies 
  inside the box.

## Week 2

### Tasks Accomplished This Week

- Updated `Point` class:
  - Make use of private attributes - `self.__x` and `self.__y`.
  - Set up getter methods `get_x` and `get_y` to be able to call the attributes outside the class.
  - Transferred the function to check if a coordiante is inside the set boundary to be within the Point class to store methods in relevant files: `is_in_boundary(self, boundary_min, boundary_max)`.
- Created `UserInterface` class:
  - Main role will be to handle all user input and all system outputs.
  - Transferred `input_location` function from main.py to be handled as method in class and return a `Point` object with the entered coordinates.
    - Shows the interdependence of classes.
  - Created the `boundary_check_display` function out of the output code from Task 1 to handle appropriate print statement depending on the outcome of Point's `is_in_boundary()` method
- Created `MapVisualiser` class, currently a template for future work:
  - Created potential attributes for class that may be useful:
    - base_map variable;
    - elevation variable;
    - point list (creating an environemnt where multiple points may need to be stored, taking into account potential future scaleability of project);
    - route_line variable.
  - Placeholder methods created to:
    - Load base map and elevation;
    - Add points to list (such as current user location);
    - Set route from user location to highest ground.
- Updated main.py and `main()` function to now make use of the newly created.
  - The I/O features work like in task 1 but now functionalities spread across multiple files, classes and methods.
  - Cleaned up to reduce code clustering.
- Updated styling of all files to adhere to PEP8 styling.
  - Added docstrings and relevant comments.
  - Set restriction to all lines of code to be max 79 chars.
- Completed Task 2: Triplet Orientation.
- Created `OrientationChecker` class:
  - Derived from the `orientation` function.

### Goals for Next Week

- Continue with Task 3 to create any remaining classes that may prove to be useful for our project.
  - One idea we have is to create a PolyLine class, to work similar to the Point class but to store an object that can draw a route that may prove useful for later shortest route features.
- Begin figuring out how to load and display maps and points on said maps (Task 5).
- Go back to existing classes and add/modify methods.

### Relevant Commits

#### 24130402 Branch

- 981abe58505579a9c2f548c1c5794026e47ca588 - fix: added \_\_pycache__ to exclude committing class objects created when running program.
- 829463a40abe0510ca783877dcc1b78cbe9b5ff1 - feature: beginning of creating UI class, adding input_location and created template for boundary_check_display function.
- 8d2eb138cf7d1d0370179d1cf2c09abd4cdc59fa - feature: creating template for MapVisualiser class.
- 3d4fa0b3a7e62f24446c0d7c6be16fcc9f848ac3 - feature: completed boundary_check_display function using is_in_boundary Point method parameter.
- 5d0f28e6af717d6e39cca972a6b5fc632d1f3799 - update: Point and UserInterface style updated to follow PEP8 style guidelines.
- 2c953140d3aa056fad00ad8aee3853f694e3a81a - feature: main.py converted to work with created classes and their methods & attributes. Formatted to adhere to PEP8 style.

#### 24169591---azra Branch
- 6bc79ec038b76a14d9943d88c21d2e2b99afa88b refactor: redesigned the code 
  from if to elif (lines 7 and 32) to change the conditional statement and 
  print valid results as is required from the assignment.
- 4c3fd9e748e93a33906842567fb62ce64564b570 refactor: redesigned the code 
  from if to elif (lines 7 and 32) to change the conditional statement and 
  print valid results as is required from the assignment.
- 4c3fd9e748e93a33906842567fb62ce64564b570 feat: adding orientation.py file 
  for Task 2 (triplet orientation) and Task 3 (OOP for OrientationChecker).
- e04caed34e654faed0b35220106b0a366fb3e58c Merge branch 'main' into '24169591---azra'

#### 24165725 Branch

- eabe798c78bd6e47d42751898484616ce4804c44 - updating point class

## Week 3

### Tasks Accomplished This Week

- Refined Task 2 (renamed to `orientation.py`) and Task 3 (renamed to `orientation_checker`) 
  to be more functional for users to input their coordinates.
- Updated `MapVisualiser` class to handle base map and elevation raster files within its object methods.
- Updated `MapVisualiser` methods, `load_base_map` and `load_elevation_raster` to take the assigned files and load the maps to a variable.
- Created a complimentary `map_visualiser_test.py` to experiment with the `MapVisualiser` class, currently successfully created a test to successfully load and display the base map and elevation, however only completed it to display each individually.

### Goals for Next Week
  
- Begin allocation of remaining tasks among group members (starting from Task 4)

### Relevant Commits

#### 24169591---azra Branch
- 5124e457a4c756c95b50951842519f85ac8a4155 update: renamed individual diary 
  to have own student name included. Added orientation_test file to 
  test orientation function.
- f75ed89d50e0f168191ca9fcba9e7c760c1e64fb refactor: renamed 
  orientation_test.py to orientation.py and redesigned the code to enable user 
  to input their coordinates. also, renamed orientation.py to 
  orientation_checker.py and edited the code design for users to enter 
  their coordinates.

#### 24130402 Branch

- 66502d0cfbdf2684db877b462d2467fa78306791 - feature: added features to load a base map and elevation based on the given file path.
- 52b4c1d1b9d129d2b8af53217c9127da40939639 - feature test: created a test for MapVisualiser class to output background and elevation (currently on separate maps).

#### 24165725 Branch

- 4ee8d77875814f2332e3c07535c15d265cd01d04 - feature: updating convex_hull.py and orientation_checker.py

## Week 4

### Tasks Accomplished This Week

- Used Rasterio to read and display the Isle of Wight base map and elevation rasters
- Plot the Isle of Wight polygon vector file onto matplotlib
- Plot the Isle of Wight base map and elevation raster into matplotlib
  - Have the elevation raster overlay the basemap at an acceptable transparency level
  - Use suitable designs to display the basemap and elevation for easy reading
- Adjust the projection of the base map and elevation to be in the desired coordinate boundary
  - Line up with the isle's shapefile
- Adjust the plots axes to correctly position the rasters and vectors.
- Create a colour bar to describe the elevation levels

- Executed Task 4: 
  - Created a ConvexHull class consisting of:
    - Read and Write CSV file functions to read the x and y coordinates from input.csv;
    - Following the given pseudocode, I attempted to design a code on the gift wrapping algorithm;
    - Then, I created PlotConvexHull function for visualiation of the conves hull
    - Finally, this was all called in the main program

### Goals for Next Week
  
- Incorporate the north arrow and scalebar to fit the map plot
- Create feature to add the created point by user onto the map, at the correct coordinate point
- Decide which class to use to display the map plots (`MapVisualiser` or `UserInterface` class)
  - Update the respective class with the code needed to plot graphs (use `map_visualiser_test.py` as template for code)

### Relevant Commits

#### 24130402 Branch

163301a65f3be90fef4b68f45a2b70c88a3f07d6 - feature: using matplotlib to plot base map and elevation on same plot. Added isle .shp file to use as reference. Maps require readjusting their plot extent as they are not aligned with shapefile (correct location).

c4d822a50953ecb07d25b0ecfa78c2234635d575 - Feature: lined up the map and elevation layers accoring to their map bounds, overlaying perfectly with each other and with the shapefile.

f9669953cbfc90e96695fe750d1a6ab930d224b0 - Feature: added colour bar to explain the elevation height in metres.

#### 24169591---azra Branch

- e153f4398fcd3bc7314b6819e47861362861cfee: feat: adding convex_hull.py and output.csv (will debug in the following week as input.csv could not be read)

#### 24165725 Branch

- 629bd3bae051bccbcfc5c4267074bcb3bcbbbbe4 - Feature: updating convex_hull.py and add a distance function into point.py

- aec426443a5fe641465912971e19f4aec14e8b1d - Feature: updating convex_hull.py (adding an output function and wrapping the functions into Class ConvexHullGenerator) adding the output.csv


## Week 5

### Tasks Accomplished This Week

- Converted `map_visualiser_test.py` code into a working method to be used with `MapVisualiser` class.
  - Allows the plotting a base map, overlay it with an elevation raster and IoW shapefile
- Added use of `MapVisualiser` into `main.py` to plot a map with elevation and shapefile
  - Map generated only if the user input and functionality from previous tasks is successful
- Edited 'convex_hull.py' code for the CSV to be read.

### Goals for Next Week
  
- Incorporate the north arrow and scalebar to fit the map plot.
- Add user input location to be plotted into the map if it passes the point checks.
- Identify how to tackle future tasks.
- Merge current work into main branch.
- Complete ConvexHull class.

### Relevant Commits

#### 24130402 Branch

a981d1b9af36233a09e60c158b795b40501f6baa - Feature: transformed map_visualiser_test.py code into a MapVisualiser method to plot and display the map.

1678bcb637a94d933489e9e70388454a6a7dd5b8 - Feature: updated main() to now handle MapVisualiser and display the map plots.

#### 24169591---azra Branch

- 04bc687c943676f1ee86376094180bc5e6d1455c: refactor: edited ReadPointsFromCSV Function to make input.csv readable in ConvexHull Class

- b27f42b966f40a2a009977f8384dd484635e2342: refactor: omitted initialiser function to simplify the OrientationChecker class to aid in development of ConvexHull class

- 973927b97f39e3b57e54685ce4eb8b42d57b0dd4: refactor: omitted debug for ReadPointsFromCSV function

#### 24165725 Branch

- db2f2176f8d1073323d62e1af8d58ea8b3f1bf9b - Feature: updating convex_hull.py by adding new functions to checking missing points

## Week 6

### Tasks Accomplished This Week

- Added feature to plot the user point as a red point IF it is within the required boundary.
- Created the map plot to be 20km x 20km with the user point at the centre of the plot.
- Converted the raster file to only load in a 5km x 5km window with the user point as the centre
- Clipped the raster elevation to be shown at a 5km radius around the user point;
  - User point acts as the centre of the elevation raster.
- Fixed minor issue in main method with methods being called in program before the object creation & added the correct number of parameters to `OrientationChecker`'s `orientation_type(p, q, r)` method.
- Completed `convex.hull.py` to successfully wrap points read from `input.csv`. 
    - Numerous debugs were executed including corrections in instantiations of `UserInterface` and `orientation_result`.
    - Added feature to utilise getter methods for x and y points of `WritePointstoCSV`, and `LeftMostPoint` in `convex.hull.py`.

### Goals for Next Week
  
- Find and plot the highest point within the 5km raster buffer from the user location point
- Clean program's styling to adhere to PEP8.
- Add more informative docstring descriptions of methods
- Create `Geometry` class to act as parent class to vector classes (`Point` and any potential future classes)
  - Create a legend to display the plot's name and symbol.
- Complete Task 6.
- Begin Task 7 by attempting to allocate certain tasks among group members equally.

### Relevant Commits

#### 24130402 Branch

9d94d8cccc4ff9c381af7ca611af9a7dba063920 - Feature: utilised user input to store it in MapVisualiser object and load it onto map.

6f625bd11edf760eeb45ebd2e488007e7f3b2224 - Fix: added function to plot a 20km x 20km map with the user point in the centre.

6346922a6e4c5d10eb74ec20d3df280941a9fff5 - feature TODO: converted the raster data to open up in a 5x5 km window (currently not a circular buffer; to work on).

f3091083de279b4580728962bd40fb85ba505531 - Feature: Updated the raster to now be shown as a circle radius around point. Used Matplotlib.patches Circle to plot the radius circle and clip the raster to the circle.

04992f839ac512bd0c19ac7b6ebd0d2c90b03c0a (main branch) - Fix: corrected merge mistakes. added correct parameters to orientationChecker. re-ordered code in main.py so that it runs in correct order (initialising classes before calling class methods).

#### 24169591---azra Branch

0ae2a4a17ff5f7e9237b2fbe16913d76cd5de1ec : feature : added input_triplet_points function for UserInterface class to ease users for triplet points input in the main branch (if agreed collectively).

151f81f9a7d6819012bebc39ed20eabbdd0dab73 : feature : re-added input_triplet_points function for OrientationChecker class and main.py.

7cbe06231d23d5af14f6103ffb82f21312f251c7 : fix: corrected in instantiating UserInterface.

53bb6b9440c905c5ce7ad341343a54f2ca5260f1 : fix: corrected in instantiating orientation_result.

c2718a0ab1cfd7a07aeef0da1366ec8df200de8e : feature : used getter methods for x and y points for convex_hull.py.

9a509960419edf0797d24a3ac4127bdf38b287c9 : fix: added getter methods for x and y points in annotation of plot function.

492c86fc8157231de9b02fe361d34746d95c1067 : refactor : passed the initialiser for ease of convex_hull.py usage.

0d8b1a9ac4d0bae46b61f4a6e6c24b61bfd46acc : feat: output points of convex hull based from convex_hull.py.

## Week 7

### Tasks Accomplished This Week

- Added `Geometry` class to act as parent class for all vector classes (current like `Point` and any future classes)
  - Added `label` attibutes to be used within all vector classes, to create labels for each object for legend description
- Added new functionality to use object label attribute as the plot's label, which is then handled and displayed in the map's legend
- Add comments to convex_hull_24165725 and merge it into main branch. This code can solve the problem of multiple points on a tilted line
- The pandas package was successfully used to read roadnodes data in json file

### Goals for Next Week

- Begin working on task 7 code.
- Finish task 6 code to calculate and display highest point within a 5km radius of user location
- Begin thinking about additional "creative" features for more marks
  - Idea: create an algorithm to identify if a point is within Isle of Wight land.
    - Use IoW shapefile polygon to plot on map (transparent to not show and create noise)
    - Create a ray-casting algorithm to be used for each point, only plotting if it is within the island

### Relevant Commits

#### 24130402 Branch

8e74744b57bb631c132ab898a2ce2c8161af7bec - Feature: Created Geometry parent class and gave Point inheritance. Geometry used to give label names to all future vector objects.

f1b96876b66975f0fb7f54d32408aefb24fd2902 - Feature: added user location label to user location Point object.

14dadb9730db914448964b74025e7a09229f327c - Feature: added user location label to plot using Point object methods. Added legend to plot.

#### 24165725 Branch

06625f582461429bd1ba2e8ddeae9779a7b4af3b - Feature: adding read_road_nodes function to nearest_itn.py 

#### 24169591---azra Branch

7b6bc7ad5817690fdf014e6df5b2c88a49a18b41: refactor: removed brackets for output x and y coordinates in output.csv.

2b5266057484271bf3db99f100d1b74544f5b762: feat: added pseudocode in nearest_transport_network.py in personal branch to begin Task 7.

## Week 8

### Tasks Accomplished This Week

- Began on finding other available routes for creativity marks in `multiple_route_display.py`:
  - Read solent_itn.json file to retrieve all the nodes as taught in lecture on reading files
  - Create graph representation of the nodes using scripts as taught in lecture
    - The start node is found via the user's location followed by finding the nearest node from the user's location
  - Attempted to visualise up to 3 routes to be used as an overlay to the basemap of the Isle of Wight:
    - This is done by visualising the different edges in 3 different colours (i.e blue, green and orange)
    - The purpose of this algorithm is to display to the user on the other options available for evacuation
    - The initial plan for this algorithm is to create a Multi-Criteria Decision Analysis (MCDA) of the routes but    
    because of the current obstacle of the large graph representation, this has turned into a multiple route display algorithm. This will be discussed with the other group members on the desired outcome of the algorithm. 
- Created file to add ray casting algorithm, taking a user input location to check if it is within the polygon by checking the intersect count of the ray with the polygon.
- Integrated the ray casting algorithm functions into the main project classes to work in the project.
- Fixed a couple bugs blocking the program from running in main branch
  - Fixed program styling to be in PEP8 style.

### Goals for Next Week

- Complete `multiple_route_display.py` to be implemented `with main.py`
- Implement other supporting ideas for creativity marks:
    - Any of the convex hull algorithm to be implemented with other programmes.
- Add the highest point algorithm to work with the rest of the program to show on the map.

### Relevant Commits

#### 24169591---azra Branch

9d813d21aa16e7c9372055000815c7d2183f26a1: feat: MCDA of all route paths (program is incomplete and deleted nearest_transport_network.py is deleted as the task is completed by another group member already given that the deleted file is only in pseudocode format).

e0aab4110ecb1f899da4515212bfdad7665d3888: feat: MCDA of all routes (finding all routes via solent_itn.json file and attempt to visualise all routes for user).

b79fb222355e10610a2e71c13e41edcdb682a42f: feat: renamed to multiple_route_display.py to display up to 3 routes for user and update on Week 8 Individual diary.

#### 24130402 Branch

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

- Completed nearest ITN identification based on user point using road link and node shapefiles
- Converted said ITN features into functions to allow for integration into main project for future
- Completed a portion of the creativity marks (multiple_route_display.py) to show users 3 possible routes including the shortest route.
  - This included the graph representation of the road link and node and finding the shortest route as crucial elements in running the programme.

### Goals for Next Week

- Continue working on creative features for friday
- Create presentation for Friday
- Work on task 7 to integrate functionality into the program

### Relevant Commits

#### 24130402 Branch

- 4b277f1d4a0916f2174f14d200527a46d77cbc7c - New Feature: experimenting with node and link shapefiles from road to begin ITN analysis.
- 13a119cde7a0f369ebd2cae1961eee4215004c12 - Feature progress: Managed to place all road nodes into rtree index and find a nearest point object. TODO: extract data about node to identify which one it is.
- 7b5352c34631dd093a1a6518a6444e322a3ac1ca - Feature: extracted information about nearest to point and plotted it on the map.
- 20a99b60d67a643d39403b06cd74572e329151f7 - Feature: plotted a fake test highest point coordinate and find its highest node to start working on Dijkstras shortest pathing.
- 603a9c97f550a7d466b9519871cfd126e6c758a7 - Feature: converted repeating code to work in function to create resuable functions. Preparing to integrate work into main program.

#### 24169591---azra Branch

d03647a638fc376302a0e6cf71f31f1a17006c3b: feat: calculate_weight, update_weights functions to fit with Naismith's Rule to get the shortest route (to debug this)

ab3955535cf7c32cb67f14a8d16400c81a2ee3af: fix: ensured that JSON file is correcly read and typo on setting title for map

12d8c9ef50c3f060280038172b2fbfa72b03d02d: update: removed elevation file as parameter in finding and visualing all possible routes in main function for testing

c3f38c08b8c1ec0e63f113c31bba2e4f603edb50: fix: replaced json_file to file to read road_data

d7750a5cb7301e3cb2f43b642924f628b6fda576: fix: added instantiate '()' in create graph function

39433899a1bc4161e5966ada47165862a646fcbe: fix: read x and y coordinates using geom via geopandas in finding_nearest_node function

## Term Break (Prior to Assignment Deadline)

### Tasks Accomplished This Week

- Managed to break down the `multiple_routes_display.py` to identify the nearest node for Task 7.
- Fix the style across programmes on the main branch to follow the PEP8 style standard as per assignment requirement.
- Fixed highest point identification algorithm to correctly work within 5km radius buffer
- Optimised elevation data loading to improve performance
- Developed and integrated `RoutePlanner` class for ITn nearest node identification and route calculation
- Added Naismith's rule implementation for accurate route weighting
- Upgraded map visualisation features
- Added proper road link LineString plotting for accurate route display
- Added alternative point shortest path mapping
- Added north arrow for map orientation
- Integrated scale bar for distance reference
- Add the generate_random_points() function to convex_hull_24165725.py, which will generate the point set data and check the reliability of the code. Since this function is only used for soundness, you will need to manually adjust the commented code in main() function when using this code.
- Previously, the convex_hull_24165725.py code could not handle the problem where more than three points were on the same line as the starting point. To solve this problem, a statement is added to the find_missing_points() function, which checks whether the collinear point is the starting point. When the statement is true, the loop of finding the convex hull point will be stopped to avoid errors.

### Relevant Commits

#### 24169591---azra Branch

d27505814f68413b109b70a113d345393a62a805: style: fixed PEP8 style for nearest_node.py

41e77c6185d3aed225ebbc5ffc104ffbded3e118: styling fix: updated convex_hull_24169591.py to adhere to PEP8 style standard

645f3be080c613a979ce565765be24955f8f4824: styling fix: updated orientation_checker.py to adhere to PEP8 style standard

6b6f57d47dfb9d0ff84ba7b732f803bf8678553a: styling fix: updated orientation.py to adhere to PEP8 style standard

### 24130402 Branch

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

### 24165725 Branch

- 629bb3385f51015c48f5834a5cce0a5157f22ecc - Feature: updating convex_hull_24165725.py

## Program FAQ

### How to Run the Main Program
- Given that the user has the necessary material folder, `main.py` file contains the necessary method (i.e in `main`) to run all the requirements for the group assignment from Task 1 to 8, except for task 4 where the folders are their own standalone programs (i.e `convex_hull_24156725.py` and `convex_hull_24169591.py`).

  - Once the code is run in the `main.py`, the programe will ask the user to enter their current input location in Easting and Northing coordinates.

  - From here, the user does not need to carry out any further action as the program will now proceed to run.

  - Hence, the program will run and display as follows:

    - Determine whether the coordinates are inside or outside the boundary box:
      - If the coordinates are within the (boundary) box, the following message will be printed:
        "The coordinate {point} is WITHIN the box!".
      - If the coordinates are outside the (boundary) box, the following message will be printed:
        "The coordinate {point} is OUTSIDE the box!". The program then also tells the user that the program will exit through another message following that: "Entered location is outside set boundary: Program exiting".

    - Point in Polygon Test using Ray Cast Algorithm to determine if coordinates are within Isle of Wight (as part of creativity mark):
      - If the coordinates are inside the shapefile of the Isle of Wight, the following message will be printed:
        "The coordinate {point} is WITHIN Isle of Wight!".
      - If the coordinates are outside the shapefile of the Isle of Wight, the following message will be printed:
        "The coordinate {point} is OUTSIDE Isle of Wight!". The program then also tells the user that the program will exit through another message following that: "Entered location is not on land: Program exiting".
    
    - Highest elevation within 5KM:
      - This is determined from the user's location and returned in metres as units for the highest elevation value.

    - Coordinates of point:
      - The coordinates of the highest elevation within 5KM are printed in Easting and Northing.

    - 95% Highest elevation within 5KM (as part of creativity mark):
      - The second highest elevation within 5KM is then determined to the user also in metres as units for the highest elevation value.

    - Coordinates of point:
      - The coordinates of the second highest elevation within 5KM are printed in Easting and Northing.

    - Visualisation of the shortest path:
      - Finally, the user will be able to see the visualisation of the shortest path shown in a figure. The user will able to see the following components as well:
        - The base map of the Isle of Wight;
        - Elevation in a 5KM buffer of the user's coordinate;
        - User location;
        - Start node;
        - End node;
        - Shortest route via the highest point;
        - Shortest route via the second highest point;
        - Highest point (determined in metres); and
        - Second highest point (determined in metres).


## Information About Other Programs Relevant to Group Assignment

- In regards to Task 4 (Convex Hull), the team had all agreed to have both solutions pushed to the main branch (i.e `convex_hull_24156725.py` and `convex_hull_24169591.py`) to show that there was a diverse approach in tackling the task.
So, the user will be able to see the multiple solutions from there.

  - Each convex hull file was read from the same `input.csv` file and the respective convex hull points were written in the their corresponding `output.csv` file as follow:
    - `convex_hull_24156725.py`: Output of convex hull points in `output.csv`
    - `convex_hull_24169591.py`: Output of convex hull points in `output_24169591.csv`

- `multiple_routes_display.py` as part of creativity mark

  - In this file, the program acts as its own standalone environment where prior its creation, Task 7 and 8 were incomplete.
  - The user will only need to input their location in the `main` method in easting and northing coordinates to visualise the 
    three possible and different routes available to take.


### Additions Implemented to the Main Program
- A few additions being: Point in Polygon Test; and 95% Highest elevation within 5KM, were implemented to the main program that may impact the way the program would have run differently as expected during submission. To clarify this matter, the added components will be explained below: 

  - Point in Polygon Test:
    - This test is carried out via the ray cast algorithm in `ray-tracing.py` where the coordinates are also checked if it is within or outside the shapefile of the Isle of Wight.
    - The purpose of this is to check whether the user's coordinates are within the Isle of Wight and can be regarded as useful additional information.
    - The implementation of this method should not have any major impact on the program and will still enable the user to find the shortest path.

  - 95% Highest elevation within 5KM:
    - This information will be shown to the user on the other available highest point within the 5KM buffer of the user's location. 
    - The purpose of this is to also provide useful additional information during route planning.
    - The user will be able to see this information in the map visualisation as well.
    - Again, the implementation of this method should not have any major impact on the program and will still enable the user to find the shortest path.
