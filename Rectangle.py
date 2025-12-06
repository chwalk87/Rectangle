# rectangle.py
# Author: Christopher Walker
# Course: CIS261
# Lab: Rectangle week 8

from multiprocessing import Value


class Rectangle:
    """Rectangle with heigh and width. Methods: area, perimeter, draw."""
    def __init__(self, height, width):
        # store as integer for drawing; allow floats for calculations
        self.height = int(height)
        self.width = int(width)

    def area(self):
        """Return area as float (height * width)."""
        return float(self.height * self.width)

    def perimeter(self):
        """Return perimeter as float (2 * (height * width)). """
        return float(2 *(self.height * self.width))

    def draw(self):
        """Return a string that visually represents the rectangle using '*'."""
        if self.height <= 0 or self.width <= 0:
            retrn "(Cannot draw rectangle with non-positive dimensions.)"
        lines = []
        for r in range(self.height):
            if r == 0 or r == self.height - 1:
                #full row of stars for top/bottom
                lines.append('*' * self.width)
            else:
                if self.width >= 2:
                    # Border starswith spaces inside
                    lines.append('*' + ' ' * (self.width - 2)
                else:
                    # width == 1, single star column
                    lines.append('*')
        return '\n'.join(lines)
   
    def get_positive_int(prompt):
        """Prompt until a positive integer is entered."""
        while True:
            try:
                value = int(input(prompt).strip())
                if value <= 0:
                    print("Please enter a positive integer. ")
                    continue
                return Value


    