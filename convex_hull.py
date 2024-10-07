from plotter import Plotter


def main():
    print('read polygon.csv')

    print('read input.csv')
    points = []
    print('calculate points that are part of the convex hull')
    hull = []

    print('write output.csv')

    print('plot polygon and points')
    plotter = Plotter(points, hull, title="Convex Hull Visualization")
    plotter.plot()


if __name__ == '__main__':
    main()