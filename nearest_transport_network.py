# read ITNnodes
# build Rtree
# find nearest node
# create r tree
# insert into r tree
# query r tree from point
# find nearest network

Function FindNearestITNNodes(userLocation, highestPoint, ITNNodes):
    # Initialise R-tree with ITN nodes (assumed that R-tree format is pre-loaded)
    rtree = BuildRTree(ITNNodes)
    
    # Find the nearest ITN node to the user
    nearestUserNode = FindNearestNode(userLocation, rtree)
    
    # Find the nearest ITN node to the highest point
    nearestHighestPointNode = FindNearestNode(highestPoint, rtree)
    
    # Return both nearest nodes
    Return nearestUserNode, nearestHighestPointNode

Function BuildRTree(ITNNodes):
    # Insert all ITN nodes into the R-tree
    rtree = CreateEmptyRTree()
    For each node in ITNNodes:
        InsertIntoRTree(rtree, node)
    Return rtree

Function FindNearestNode(point, rtree):
    # Query the R-tree for the nearest node to the given point
    nearestNode = QueryRTree(rtree, point)
    Return nearestNode

Function CreateEmptyRTree():
    # Initialize an empty R-tree
    Return New RTree()

Function InsertIntoRTree(rtree, node):
    # Insert the given node into the R-tree
    Insert(rtree, node.coordinate)

Function QueryRTree(rtree, point):
    # Perform a spatial query to find the nearest node in the R-tree
    nearestNode = SearchNearest(rtree, point)
    Return nearestNode

Function SearchNearest(rtree, point):
    # This function uses the R-tree's nearest neighbor search
    # Return the node closest to the 'point' based on spatial proximity
    Return NearestNeighborSearch(rtree, point)

Function NearestNeighborSearch(rtree, point):
    # Find the nearest point in the R-tree
    # This is typically an R-tree search that computes distances
    Return ClosestNodeFrom(rtree, point)