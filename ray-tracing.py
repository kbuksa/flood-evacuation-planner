import geopandas as gpd
from shapely.geometry import LineString
import numpy as np
import matplotlib.pyplot as plt


from point import Point
from user_interface import UserInterface

# Ray-Casting Algorithm test on inside point

def polygon_handling(point_x, point_y, polygon):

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

def is_on_line (point_x, point_y, px1, py1, px2, py2):
    # Is on line boolean check
    return ((point_y - py1) * (px2 - px1) == (py2 - py1) * (point_x - px1)) \
    or (point_y == py1 == py2)

def rey_casting_algorithm(point_x, point_y, polygon):
    
    # Set count for how many intersections
    intersect_count = 0

    # Get all points of polygon
    polygon_points = list(polygon.exterior.coords)

    # For each point in polygon
    for i in range(len(polygon_points) - 1):
        # Get the (x,y) of current and next point.
        # Coordinates used to make line for intersection check
        # with point ray
        px1, py1 = polygon_points[i]
        px2, py2 = polygon_points[i+1]

        # If point ray crosses line of polygon
        if ((py1 <= point_y <= py2) or (py2 <= point_y <= py1) and \
        is_on_line(point_x, point_y, px1, py1, px2, py2)):
            # Counter incremented
            intersect_count += 1

    # Return boolean of check if odd number of intersections
    return intersect_count % 2 == 1

def main():
    # Load IoW shapefile
    shapefile_iow = "./Material/shape/isle_of_wight.shp"

    program_ui = UserInterface()

    # Boundary box coordinates
    BOUNDARY_MIN = (430000, 80000) # Lower left box boundary check
    BOUNDARY_MAX = (465000, 95000) # Upper right box boundary check


    # Point test cases created
    # Replicates the user entry point creation
    inside_point = Point("Inside", 439619, 85800)
    outside_point = Point("Outside", 439619, 81000)

    inside_x = inside_point.get_x()
    inside_y = inside_point.get_y()

    outside_x = outside_point.get_x()
    outside_y = outside_point.get_y()

    shape_data = gpd.read_file(shapefile_iow)

    print("number of geometry records: ", len(shape_data))

    iow_polygon = shape_data.geometry.iloc[0]
        
    inside_ray = polygon_handling(inside_x, inside_y, iow_polygon)

    outside_ray = polygon_handling(outside_x, outside_y, iow_polygon)

    print(f"({inside_x}, {inside_y}) is {inside_ray}")

    print(f"({outside_x}, {outside_y}) is {outside_ray}")

    # # plot what is currently present
    # fig, ax = plt.subplots(figsize=(10, 10))

    # # Overlay the shapefile 
    # shape_data.plot(ax=ax, edgecolor="black", 
    #                 facecolor="lightgreen", linewidth=1)

    # # Plot line from point to beyond polygon
    # plt.plot(x, y, color = "blue")

    # # Plotting points on graph
    # plt.scatter(inside_point.get_x(), inside_point.get_y(), color = "blue", 
    #             label=inside_point.get_label())

    # plt.scatter(outside_point.get_x(), outside_point.get_y(), color = "red", 
    #             label=outside_point.get_label())


    # # plt.plot(outside_line)


    # # Show the plot
    # plt.legend()
    # plt.show()

if __name__ == "__main__":
    main()