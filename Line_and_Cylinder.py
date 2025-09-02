class Line:
    """
    A class to represent a line between two coordinate points.
    """

    def __init__(self, coor1, coor2):
        """
        Initialize with two coordinate tuples (x, y).
        """
        self.coor1 = coor1
        self.coor2 = coor2

    def distance(self):
        """
        Calculate the Euclidean distance between two points.
        """
        x1, y1 = self.coor1
        x2, y2 = self.coor2
        return (((x2 - x1) ** 2 + (y2 - y1) ** 2)) ** 0.5

    def slope(self):
        """
        Calculate the slope of the line between two points.
        """
        x1, y1 = self.coor1
        x2, y2 = self.coor2
        return (y2 - y1) / (x2 - x1)

class Cylinder:
    """
    A class to represent a cylinder and calculate its properties.
    """

    pi = 3.14  # Class variable for pi

    def __init__(self, height=1, radius=1):
        """
        Initialize the cylinder with height and radius.
        
        Args:
            height (float): Height of the cylinder. Default = 1.
            radius (float): Radius of the cylinder. Default = 1.
        """
        self.height = height
        self.radius = radius

    def volume(self):
        """
        Calculate the volume of the cylinder.
        
        Formula: V = π * r^2 * h
        """
        return self.pi * self.height * (self.radius ** 2)

    def surface_area(self):
        """
        Calculate the surface area of the cylinder.
        
        Formula: A = 2πrh + 2πr^2
        """
        return 2 * self.pi * self.radius * self.height + 2 * self.pi * (self.radius ** 2)

# Example for Line class
c1 = (3, 2)
c2 = (8, 10)
my_line = Line(c1, c2)
print("Line Distance:", my_line.distance())
print("Line Slope:", my_line.slope())

# Example for Cylinder class
c = Cylinder(2, 3)
print("Cylinder Volume:", c.volume())
print("Cylinder Surface Area:", c.surface_area())
