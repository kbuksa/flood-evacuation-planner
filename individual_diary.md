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

ef17dee84329af9a25ad230bcc95ea03663036cd - feature: initialising main.py with box boundary constants and setting the main() and boundary_check() functions

68b85d0903a3667fb3776ec01d460801710f8a88 - feature: Task 1 complete. Takes user easting/northing entries and checks if they are within the boundary. Outputs appropriate message.
