import pandas as pd
from rtree import index
from point import Point


def read_json_file(json_file):
    '''
    read the json file, and the points of each road are stored as a list,
    and the sets of points are also stored as a list
    :param json_file:
    :return json_point_list:
    '''
    json_point_list = []
    json_data = pd.read_json(json_file)
    for i in range(len(json_data)):
        # json_line = json_data.iloc[0, 0]
        #json_line = json_data.iloc[i, 0]
        #list_json_line = json_line['coords']
        if json_data.iloc[i, 0]['coords'] is not None:
            json_line = json_data.iloc[i, 0]['coords']
            print(json_line)
            point_list = []
            json_line_len = len(json_line)
            for j in range(len(json_line)):
                x = json_line[j][0]
                y = json_line[j][1]
                point_list.append(Point(x, y))
                print(point_list[j].get_x(), point_list[j].get_y())
            json_point_list.append(point_list)
    return json_point_list



def main():
    '''
    task goal:
    find the nearest Integrated Transport Network (ITN) node to 'some point'
    '''
    # json_file = "./Material/itn/solent_itn.json" # don't know how to use this
    json_file = "E:/Co/GP/Material/itn/solent_itn.json"
    json_point_list = []
    json_point_list = read_json_file(json_file, json_point_list)






if __name__ == '__main__':
    main()