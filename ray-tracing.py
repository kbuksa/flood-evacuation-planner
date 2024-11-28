import geopandas as gpd
from shapely.geometry import LineString
import numpy as np
import matplotlib.pyplot as plt


from point import Point
from user_interface import UserInterface


# Load IoW shapefile
shapefile_iow = "./Material/shape/isle_of_wight.shp"

program_ui = UserInterface()

# Boundary box coordinates
BOUNDARY_MIN = (430000, 80000) # Lower left box boundary check
BOUNDARY_MAX = (465000, 95000) # Upper right box boundary check

# replicates self.__point_list attribute from MapVisualiser


# Point test cases created
# Replicates the user entry point creation
inside_point = Point("Inside", 439619, 85800)
outside_point = Point("Outside", 439619, 81000)

inside_x = inside_point.get_x()
inside_y = inside_point.get_y()


# Create infinite line
inside_line = LineString([(inside_x, inside_y), (inside_x+(BOUNDARY_MAX[0]-BOUNDARY_MIN[0]), inside_y)])
x, y = inside_line.xy
# outside_line = LineString([(outside_point.get_x(), outside_point.get_y()), 
#                            (BOUNDARY_MAX[0], outside_point.get_y())])

# reading IoW shapefile
# replicates load_shapefile() function from MapVisualiser
shape_data = gpd.read_file(shapefile_iow)

# plot what is currently present
fig, ax = plt.subplots(figsize=(10, 10))

# Overlay the shapefile 
shape_data.plot(ax=ax, edgecolor="black", 
                facecolor="lightgreen", linewidth=1)

# Plot line from point to beyond polygon
plt.plot(x, y, color = "blue")

# Plotting points on graph
plt.scatter(inside_point.get_x(), inside_point.get_y(), color = "blue", 
            label=inside_point.get_label())

plt.scatter(outside_point.get_x(), outside_point.get_y(), color = "red", 
            label=outside_point.get_label())


# plt.plot(outside_line)


# Show the plot
plt.legend()
plt.show()

# # Ray-Casting Algorithm test on inside point
# intersect_count = 0
# x_point = inside_point.get_x()
# y_point = inside_point.get_y()
# polygon_lines = len(shape_data)

# for i in range(polygon_lines):
#     if 