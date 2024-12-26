import geopandas as gpd
from shapely.geometry import LineString
import numpy as np
import matplotlib.pyplot as plt


from point import Point
from user_interface import UserInterface

# Ray-Casting Algorithm test on inside point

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

def x_intercept(point_y, px1, py1, px2, py2):
    # calculation for the x intercept
    return ((point_y - py1) / (py2 - py1)) * (px2 - px1) + px1

def rey_casting_algorithm(point_x, point_y, polygon):
    
    # Set count for how many intersections
    intersect_count = 0

    # Get all points of polygon
    polygon_points = list(polygon.exterior.coords)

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

        # check if the ray is crossing vertices of polygon
        if (py1 < point_y) != (py2 < point_y):
            # get the x-intersect of ray and polygon line
            x_intersect = x_intercept(point_y, px1, py1, px2, py2)

            # check if the intercept is right of point
            if point_x < x_intersect:
                # Counter incremented
                intersect_count += 1
    print("count: ", intersect_count)
    # Return boolean of check if odd number of intersections
    return intersect_count % 2 == 1

def main():
    # Boundary box coordinates
    BOUNDARY_MIN = (430000, 80000) # Lower left box boundary check
    BOUNDARY_MAX = (465000, 95000) # Upper right box boundary check

    # Load IoW shapefile
    shapefile_iow = "./Material/shape/isle_of_wight.shp"

    program_ui = UserInterface()

    # store points
    points = []

    # User point
    user_location = program_ui.input_location()


    # Point test cases created
    # Replicates the user entry point creation
    # inside_point_1 = Point("Inside", 439619, 85800)
    # points.append(inside_point_1)
    # outside_point_1 = Point("Outside", 439619, 81000)
    # points.append(outside_point_1)
    # inside_point_2 = Point("Inside", 454000, 88235)
    # points.append(inside_point_2)
    # outside_point_2 = Point("Outside", 460000, 94000)
    # points.append(outside_point_2)

    # Test coordinates
    # inside_x_1 = inside_point_1.get_x()
    # inside_y_1 = inside_point_1.get_y()

    # outside_x_1 = outside_point_1.get_x()
    # outside_y_1 = outside_point_1.get_y()

    # inside_x_2 = inside_point_2.get_x()
    # inside_y_2 = inside_point_2.get_y()

    # outside_x_2 = outside_point_2.get_x()
    # outside_y_2 = outside_point_2.get_y()

    shape_data = gpd.read_file(shapefile_iow)

    # Create list to store all polygon records in shapefile
    all_polygons = []

    # Add each polygon geometry record into list
    for polygon in shape_data.geometry:
        all_polygons.append(polygon)

    print(all_polygons)

    user_ray = polygon_handling(user_location.get_x(), user_location.get_y(), 
                                all_polygons)
    
    # # Run ray casting algorithm on all test cases
    # inside_ray1 = polygon_handling(inside_x_1, inside_y_1, 
    #                                all_polygons)
    # print("---")
    # outside_ray1 = polygon_handling(outside_x_1, outside_y_1, 
    #                                 all_polygons)
    # print("---")
    # inside_ray2 = polygon_handling(inside_x_2, inside_y_2, 
    #                                all_polygons)
    # print("---")
    # outside_ray2 = polygon_handling(outside_x_2, outside_y_2, 
    #                                 all_polygons)
    # print("---")

    # print(f"Inside test 1: ({inside_x_1}, {inside_y_1}) is {inside_ray1}")

    # print(f"Outside test 1:({outside_x_1}, {outside_y_1}) is {outside_ray1}")

    # print(f"Inside test 1: ({inside_x_2}, {inside_y_2}) is {inside_ray2}")

    # print(f"Outside test 1:({outside_x_2}, {outside_y_2}) is {outside_ray2}")

    print(f"USER test: ({user_location.get_x()}, {user_location.get_y()}) \
          is {user_ray}")

    fig, ax = plt.subplots(figsize=(10, 10))

    # Overlay the shapefile 
    shape_data.plot(ax=ax, edgecolor="black", 
                    facecolor="lightgreen", linewidth=1)
    
    # for point in points:
    #     ax.plot(point.get_x(), point.get_y(), 'ro', label=point.get_label())
    #     ax.plot([point.get_x(), BOUNDARY_MAX[0]], 
    #             [point.get_y(), point.get_y()], color='red', linewidth=1)

    ax.plot(user_location.get_x(), user_location.get_y(), 
            'bo', label=user_location.get_label())
    ax.plot([user_location.get_x(), BOUNDARY_MAX[0]+3000], 
                [user_location.get_y(), user_location.get_y()], 
                color='red', linewidth=0.5, label="ray")

    # Show the plot
    plt.legend()
    plt.show()

if __name__ == "__main__":
    main()