import pandas as pd
from rtree import index
from point import Point

def read_json_file(json_file):
    json_data = pd.read_json(json_file)
    return json_data

def main():
    '''
    task goal:
    find the nearest Integrated Transport Network (ITN) node to 'somepoint'
    '''
    # json_file = "./Material/itn/solent_itn.json"
    json_file = "E:/Co/GP/Material/itn/solent_itn.json"
    json_data = read_json_file(json_file)
    # print(json_data)
    #print(print(json_data.head()))
    #print('\n')
    json_line = json_data.iloc[0,0] # row 0, column 0
    print(json_line)
    #print('\n')
    # if 'coords' in json_line:
    #     print(json_line['coords'])
    list_json_line = json_line['coords']  #获取点集
    # print(type(json_line['coords']))  # list
    # print(list_json_line[0])
    # print(type(list_json_line[0])) # list
    list_point_line = Point(list_json_line[0][0], list_json_line[0][1]) #获取一个点
    # print(list_point_line.get_x(), 'asdfa', list_point_line.get_y())
    print(len(list_json_line))
    # get each row of the dataframe
    # get the 'coords' (which is a list)
    # put each point list into a Point
    #





if __name__ == '__main__':
    main()