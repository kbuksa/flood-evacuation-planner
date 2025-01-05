class Geometry:
    
    def __init__(self, label=None, colour=None):
        self.__label = label
        self.__colour = colour

    def get_label(self):
        return self.__label
    
    def get_colour(self):
        return self.__colour