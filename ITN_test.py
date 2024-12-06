from rtree import index
import networkx as nx
import geopandas as gpd
import matplotlib.pyplot as plt

def node_index_insertion(idx, node_file):
    """
    Takes node data and iterates over each record to extract x & y values
    to insert into tree index.
    """
    # Iterate over all records in road nodes dataframe
    for n, point in node_file.iterrows():
        # Get the x and y coords from geometry column
        x, y = point.geometry.x, point.geometry.y

        # Insert into index
        idx.insert(n, (x, y, x, y), point)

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

    # Run function to add nodes to index
    node_index_insertion(idx, iow_road_nodes)

    # Finding coordinates of nearest node to user point
    user_node_x, user_node_y = nearest_node_to_point(user_point, idx)

    # Finding coordinates of nearest node to highest point
    highest_node_x, highest_node_y = nearest_node_to_point(highest_point_test, 
                                                           idx)

    # Creating plot for shapefile attributes
    fig, ax = plt.subplots(figsize=(10, 10))

    iow.plot(ax=ax, facecolor="none", edgecolor="black") # IoW outline plot
    ax.plot(user_point[0], user_point[1], 
            'o', color="red",
              label="user point") # User point plot
    ax.plot(user_node_x, user_node_y, 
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