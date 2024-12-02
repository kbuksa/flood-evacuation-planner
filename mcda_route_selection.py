#finding MCDA for route selection - extension of Task 8
#find all possible paths using NetworkX first

# URL reference for MCDA: https://www.analyticsvidhya.com/blog/2023/05/multi-criteria-decision-making-using-ahp-in-python/

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

class MCDARouteSelection:
    '''
    Read pairwise comparison matrix.
    Returns matrix as attributes.
    ''' 
    def ahp_attributes(ReadPointsfromCSV):
        '''
        Create priority index by providing the attributes data to this function.
        '''
        # Creating an array of sum of values in each column
        sum_array = np.array(ReadPointsfromCSV.sum(numeric_only=True))
        # Creating a normalized pairwise comparison matrix.
        # By dividing each column cell value with the sum of the respective column.
        cell_by_sum = ReadPointsfromCSV.div(sum_array,axis=1)
        # Creating Priority index by taking avg of each row
        priority_df = pd.DataFrame(cell_by_sum.mean(axis=1),
                                index=ReadPointsfromCSV.index,columns=['priority index'])
        priority_df = priority_df.transpose()
        return priority_df


