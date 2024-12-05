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

    # Test user point to find nearest node to it
    user_point = (459619, 88800)

    # Creating an rtree index
    idx = index.Index()

    # Iterate over all records in road nodes dataframe
    for n, point in iow_road_nodes.iterrows():
        # Get the x and y coords from geometry column
        x, y = point.geometry.x, point.geometry.y

        # Insert into index
        idx.insert(n, (x, y, x, y), point)
    
    # Find the nearest node to user point and return without object wrapper
    nearest_node = list(idx.nearest(user_point, 1, objects=True))

    # Confirming that there is in fact a nearest node found
    # Checking if there is only 1 item
    print("Nearest node: ", nearest_node,
          "\nCount of nearest nodes: ", len(nearest_node))

    # Creating plot for shapefile attributes
    fig, ax = plt.subplots(figsize=(10, 10))

    iow.plot(ax=ax, facecolor="none", edgecolor="black") # IoW outline
    ax.plot(user_point[0], user_point[1], 
            'ro', label="user point") # User point
    iow_road_nodes.plot(ax=ax, markersize=0.5, alpha=0.4, 
                        color="blue", label="road nodes") # Road nodes
    iow_road.plot(ax=ax, linewidth=0.8, alpha=0.4,
                  color="green", label="road links") # Road links
    plt.legend()
    plt.show()

    


if __name__ == "__main__":
    main()