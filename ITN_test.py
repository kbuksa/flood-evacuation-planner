from rtree import index
import networkx as nx
import geopandas as gpd
import matplotlib.pyplot as plt
    
def main():
    iow_nodes_file  = "./Material/roads/nodes.shp"
    iow_poly = "./Material/shape/isle_of_wight.shp"
    iow_roads = "./Material/roads/links.shp"

    iow_road_nodes = gpd.read_file(iow_nodes_file)
    iow = gpd.read_file(iow_poly)
    iow_road = gpd.read_file(iow_roads)

    print(iow_road_nodes.columns.tolist())
    print(iow_road_nodes.head())

    fig, ax = plt.subplots(figsize=(10, 10))

    iow.plot(ax=ax, facecolor="none")
    iow_road_nodes.plot(ax=ax, markersize=0.5, color="red", label="road nodes")
    iow_road.plot(ax=ax, linewidth=0.8, color="green", label="road links")
    plt.legend()
    plt.show()

    


if __name__ == "__main__":
    main()