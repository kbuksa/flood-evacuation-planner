from rtree import index
import networkx as nx
import geopandas as gpd
import matplotlib.pyplot as plt
    
def main():
    # Storing file paths to be used
    iow_nodes_file  = "./Material/roads/nodes.shp"
    iow_poly = "./Material/shape/isle_of_wight.shp"
    iow_roads = "./Material/roads/links.shp"

    # Loading road nodes, road links and iow outline shapefiles
    iow_road_nodes = gpd.read_file(iow_nodes_file)
    iow = gpd.read_file(iow_poly)
    iow_road = gpd.read_file(iow_roads)

    # Test user point and highest point to find nearest nodes to them
    user_point = (459619, 88800)
    highest_point_test =(457333,88532)

    # Creating an rtree index
    idx = index.Index()

    # Iterate over all records in road nodes dataframe
    for n, point in iow_road_nodes.iterrows():
        # Get the x and y coords from geometry column
        x, y = point.geometry.x, point.geometry.y

        # Insert into index
        idx.insert(n, (x, y, x, y), point)
    
    # Find nearest node to user point & return without object wrapper ('raw')
    # Getting the object in a list to see its features
    # Grabbing only the first (and only) item in list: [0]
    nearest_node = list(idx.nearest(user_point, 1, objects='raw'))[0]

    # Confirming that there is in fact a nearest node found
    # Checking if there is only 1 item that has 3 variables
    print("Nearest node: \n", nearest_node,
          "\nCount of nearest nodes: ", len(nearest_node))

    # Grab all the variables of the node
    nearest_node_fid = nearest_node['fid']
    nearest_node_descriptiv = nearest_node['descriptiv']
    nearest_node_geometry = nearest_node['geometry']

    # Separate the x- and y- values to use for plotting
    nearest_node_x = nearest_node_geometry.x
    nearest_node_y = nearest_node_geometry.y

    # Find nearest node to highest point 
    # Return without object wrapper ('raw')
    # Getting the object in a list to see its features
    # Grabbing only the first (and only) item in list: [0]
    nearest_highest_node = list(idx.nearest(highest_point_test, 1, objects='raw'))[0]

    # Grab all the variables of the node
    highest_node_fid = nearest_highest_node['fid']
    highest_node_descriptiv = nearest_highest_node['descriptiv']
    highest_node_geometry = nearest_highest_node['geometry']

    # Separate the x- and y- values to use for plotting
    highest_node_x = highest_node_geometry.x
    highest_node_y = highest_node_geometry.y

    # Creating plot for shapefile attributes
    fig, ax = plt.subplots(figsize=(10, 10))

    iow.plot(ax=ax, facecolor="none", edgecolor="black") # IoW outline plot
    ax.plot(user_point[0], user_point[1], 
            'o', color="red",
              label="user point") # User point plot
    ax.plot(nearest_node_x, nearest_node_y, 
            'o', color="darkgreen", 
            label="nearest node to user point") # Nearest node to user plot
    
    ax.plot(highest_point_test[0], highest_point_test[1], 
            'o', color="orange",
              label="highest point") # Highest point plot
    ax.plot(highest_node_x, highest_node_y, 
            'o', color="darkcyan", 
            label="nearest node to highest point") # Nearest node highest plot

    iow_road_nodes.plot(ax=ax, markersize=0.9, alpha=0.4, 
                        color="blue", label="road nodes") # Road nodes plot
    iow_road.plot(ax=ax, linewidth=0.8, alpha=0.4,
                  color="gray", label="road links") # Road links plot
    plt.legend()
    plt.show()

    


if __name__ == "__main__":
    main()