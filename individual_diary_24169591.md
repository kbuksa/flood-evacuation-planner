# Individual Diary

## Week 1

### Tasks Accomplished This Week

- Set up Github on my laptop to begin the assignment.
- Completed Task 1 assignment on Sunday, 13th October 2024.
- First, I assigned x as a float for easting value together with input of 
  'Please enter easting value: ' to guide users to enter the easting value of 
  where they are currently at.
- Then, I assigned y as a float for northing value togother with input of 
  'Please enter northing value: ' to guide users to enter northing value of 
  where they are currently at.
- To check if users are within the point inside the defined box, I assigned 
  an **if statement** for x and y value. 
- I gave a range of value that was as required in the question given in Task 1 
  in ensuring that the point lies within the given range of the raster.
- If users put in the values of x and y that are within range, then users 
  should read that their point lies inside the defined box.
- Otherwise, I put an **else statement** for x and y values that do not fall 
  within the initial set range.
- In this case, users should read that their point lies outside defined box 
  and to quit the application.
- After that, I committed a change of 'style' to remove an empty line before 
  line 7.
- Finally, I synced the committed changes into my individual working branch.

### Relevant Commits

- Created own working branch on Github prior to Task 1 assignment, 
  named after my student number and name for easy identification.
- 3f5daa520178e54f427a4239e1eda1e049cb1b18 update: Week 1 Individual Diary.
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
- Completed Task 2 (Triplet Orientation) and Task 3 
  (Object Oriented Programming).
- For Task 2:
    - To begin Task 2, I inserted an import of point from Point to enable the 
      p,q, and r coordinates for orientation determination in orientation.py.
    - Once completed, a function was written to determine the orientation of 
      p,q, and r.
    - This was then followed by the allocating values of xy coordinates as 
      given in the example for p, q, and r with Point.
    - Then, to determine orientation of p,q, and r, I used condition statements.
    - Once the code is run, users can be able to see that the sequence is in 
      anti-clockwise turn.
- For Task 3:
    - In the same orientation.py file, I created the class OrientationChecker 
      with the addition of a docstring on creating the class to check the 
      triplet orientation.
    - To test the class, I ran the code in the main.py file to be 
      anticlockwise turn.

### Relevant Commits

- 6bc79ec038b76a14d9943d88c21d2e2b99afa88b refactor: redesigned the code 
  from if to elif (lines 7 and 32) to change the conditional statement and 
  print valid results as is required from the assignment.
- 4c3fd9e748e93a33906842567fb62ce64564b570 refactor: redesigned the code 
  from if to elif (lines 7 and 32) to change the conditional statement and 
  print valid results as is required from the assignment.
- 4c3fd9e748e93a33906842567fb62ce64564b570 feat: adding orientation.py file 
  for Task 2 (triplet orientation) and Task 3 (OOP for OrientationChecker).

## Week 3

### Tasks Accomplished This Week
- Refined Task 2 and 3:
  - In Task 2, I designed a code in the function for triplet orientation
    that enable users to input their coordinates for points p, q, and r which
    in return, will determine the triplet orientation.
  - As for Task 3, I used the same idea from Task 2.

### Relevant Commits

- 5124e457a4c756c95b50951842519f85ac8a4155 update: renamed individual diary 
  to have own student name included. Added orientation_test file to 
  test orientation function.
- f75ed89d50e0f168191ca9fcba9e7c760c1e64fb refactor: renamed 
  orientation_test.py to orientation.py and redesigned the code to enable user 
  to input their coordinates. also, renamed orientation.py to 
  orientation_checker.py and edited the code design for users to enter 
  their coordinates.

## Week 4

### Tasks Accomplished This Week
- Executed Task 4: 
  - Created a ConvexHull class consisting of:
    - Read and Write CSV file functions to read the x and y coordinates from input.csv;
    - Following the given pseudocode, I attempted to design a code on the gift wrapping algorithm;
    - Then, I created PlotConvexHull function for visualiation of the conves hull
    - Finally, this was all called in the main program
  - It is important to note that I given the complexity of this task and as a complete beginner, I had to utilise generative AI to assist with the debugging in the code design and execution from the given pseudocode.
  - Additonally, at this stage the task prints the message: "No points to process" indicating that input.csv could not be read hence this problem will be attempted to be fixed in this same week. Therefore, having the convex hull plots in output.csv.


### Relevant Commits

- e153f4398fcd3bc7314b6819e47861362861cfee: feat: adding convex_hull.py and output.csv (will debug in the following week as input.csv could not be read)

## Week 5

### Tasks Accomplished This Week
- Edited Task 4: 
  - The CSV reader with using try commands to attempt to read the input coordinates from input.csv
    - With the aid of Gen AI for debugging (i.eprinting commands), i found a way to specify the file path of input.csv using 'assignment-team-gecko/input.csv'.
  - Current issue is with the gift wrapping code design where the orientation is not working as it should, will follow up on the matter this week.

### Relevant Commits

- 04bc687c943676f1ee86376094180bc5e6d1455c: refactor: edited ReadPointsFromCSV Function to make input.csv readable in ConvexHull Class
- b27f42b966f40a2a009977f8384dd484635e2342: refactor: omitted initialiser function to simplify the OrientationChecker class to aid in development of ConvexHull class
- 973927b97f39e3b57e54685ce4eb8b42d57b0dd4: refactor: omitted debug for ReadPointsFromCSV function

## Week 6

### Tasks Accomplished This Week
- Completed Task 4 (Convex Hull):
  This was achieved with numerous debugging of altering getter methods of points x and y, in `LeftMostPoint` function to match with the Point class from the main branch. Other classes had to be altered as well including `plotter.py`. An instance of this in `convex_hull.py` is as follows:

  ```python
  def LeftMostPoint(self,points):
        '''Finding the Left Most Point
        '''
        left_most_index = 0
        for i in range(1, len(points)):
            if points[i].get_x() < points[left_most_index].get_x():
                left_most_index = i
            elif points [i].get_x() == points [left_most_index].get_x():
                if points [i].get_y() > points [left_most_index].get_y():
                    left_most_index = i
        return left_most_index
  ```

  The `ReadPointsFromCSV` function had to be altered a little due to a minor issue with narrowing the filepath as I realised it was in a subfolder in my local machine. Initially, I followed as what was taught in lecture but unfortunately could not be executed in my case. Thus, this was assisted with URL reference https://www.geeksforgeeks.org/reading-rows-from-a-csv-file-in-python/A and GenAI for debugging on where it went wrong. A preview of this code can be seen below:

  ```python
  def ReadPointsFromCSV(self, file_path='assignment-team-gecko/input.csv'):
        # File path specified due to local machine settings (i.e subfolder)
        points = []  # Initialise points list
        # Check if the file exists
        with open(file_path, 'r') as f: # Open file at filePath
            reader = csv.reader(f)  # Read each line in the file
            header = next(reader)  # Skip the first line (headers)
  ```

  Additionally, the convex hull ran successfully after adding the special condition when endpoint, s=0 to continue the gift wrapping in `GiftWrapping`. This was done with referring back to the pseudcode given for the respective task and GenAI (ChatGPT) to assist with debugging.
  
  ```python
  if orientation > 0 or (orientation == 0 and endpoint == points[0]):
    print(f"Updating endpoint to {s}")
    endpoint = s
    found_new_endpoint = True
  ```
  
  Other adjustments were made such as in `orientation_checker.py` where the intialiser function was passed for the ease of convex_hull.py function.

  ```python
  def __init__(self):
        """
        Ask user for p, q and r coordinates from the UserInterface class. 
        """
        pass
  ```

  After the convex hull code has been run, the output points can be seen in `output.csv`. 

  This was then followed with merging the new additions to the main branch in the main programme. It is important to note that there were few adjustments that had to be made in the main branch such as parameters and instance fixes to fit better in the main branch for the main programme to run with the collaboration of other group members.

### Relevant Commits

0ae2a4a17ff5f7e9237b2fbe16913d76cd5de1ec : feature : added input_triplet_points function for UserInterface class to ease users for triplet points input in the main branch (if agreed collectively)

151f81f9a7d6819012bebc39ed20eabbdd0dab73 : feature : readded input_triplet_points function for OrientationChecker class and main.py

7cbe06231d23d5af14f6103ffb82f21312f251c7 : fix: corrected in instantiating UserInterface

53bb6b9440c905c5ce7ad341343a54f2ca5260f1 : fix: corrected in instantiating orientation_result

c2718a0ab1cfd7a07aeef0da1366ec8df200de8e : feature : used getter methods for x and y points for convex_hull.py

9a509960419edf0797d24a3ac4127bdf38b287c9 : fix: added getter methods for x and y points in annotation of plot function

492c86fc8157231de9b02fe361d34746d95c1067 : refactor : passed the initialiser for ease of convex_hull.py usage

0d8b1a9ac4d0bae46b61f4a6e6c24b61bfd46acc : feat: output points of convex hull based from convex_hull.py

## Week 7

### Tasks Accomplished This Week

- Edited output.csv on personal and main branch to match the desired format 
- Began Task 7 by reading ITN Nodes using RTree in `nearest_transport_network.py`. A pseudocode of the task was also laid out on the logic of the task assignment through several functions:
    - Finding ITN nodes using RTree;
    - Inserting ITN nodes into RTree;
    - Find nearest node to the given point; 
    - Insert the respective node into the RTree;
    - Perform a spatial query to find the nearest node in the R-tree; and
    - Find nearest neighbour via RTree search. 
- Task 7 will be discussed this week on allocation and tackling the assignment as a team. Hence, the respective pseudocode is not finalised.


### Relevant Commits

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
    - The initial plan for this algorithm is to create a Multi-Criteria Decision Analysis (MCDA) of the routes but because of the current obstacle of the large graph representation, this has turned into a multiple route display algorithm. This will be discussed with the other group members. 


### Relevant Commits

9d813d21aa16e7c9372055000815c7d2183f26a1: feat: MCDA of all route paths (program is incomplete and deleted nearest_transport_network.py is deleted as the task is completed by another group member alreadu)

e0aab4110ecb1f899da4515212bfdad7665d3888: feat: MCDA of all routes (finding all routes via solent_itn.json file and attempt to visualise all routes for user)

b79fb222355e10610a2e71c13e41edcdb682a42f: feat: renamed to multiple_route_display.py to display up to 3 routes for user and update on Week 8 Individual diary