# rectangle.py
# Author: Christopher Walker 
# Course: CIS261
# Lab: Rectangle week 8

from typing import Union


class Rectangle:
    """Rectangle with height and width. Methods: area, perimeter, draw."""

    def __init__(self, height: Union[int, float], width: Union[int, float]) -> None:
        """
        Store numeric dimensions as floats for calculations and keep integer
        versions for drawing (floored).
        """
        self.height = float(height)
        self.width = float(width)
        self._draw_height = int(self.height)
        self._draw_width = int(self.width)

    def area(self) -> float:
        """Return area as float (height * width)."""
        return self.height * self.width

    def perimeter(self) -> float:
        """Return perimeter as float (2 * (height + width))."""
        return 2.0 * (self.height + self.width)

    def draw(self) -> str:
        """Return a string that visually represents the rectangle using '*'."""
        if self._draw_height <= 0 or self._draw_width <= 0:
            return "(Cannot draw rectangle with non-positive dimensions.)"

        lines = []
        for r in range(self._draw_height):
            if r == 0 or r == self._draw_height - 1:
                lines.append('*' * self._draw_width)
            else:
                if self._draw_width >= 2:
                    lines.append('*' + ' ' * (self._draw_width - 2) + '*')
                else:
                    lines.append('*')
        return '\n'.join(lines)


def get_positive_int(prompt: str) -> int:
    """Prompt until a positive integer is entered and return it."""
    while True:
        try:
            s = input(prompt).strip()
            value = int(s)
            if value <= 0:
                print("Please enter a positive integer.")
                continue
            return value
        except ValueError:
            print("Invalid input. Enter a positive integer.")
        except (EOFError, KeyboardInterrupt):
            print()
            raise


def ask_continue(prompt: str = "Continue (y/n): ") -> bool:
    """Ask a Continue (y/n) question. Return True for yes, False for no."""
    while True:
        try:
            ans = input(prompt).strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            raise
        if ans in ('y', 'yes'):
            return True
        if ans in ('n', 'no'):
            return False
        print("Please enter 'y' or 'n'.")


if __name__ == "__main__":
    # Interactive loop: repeat until user answers 'n' to "Continue (y/n)"
    try:
        while True:
            try:
                h = get_positive_int("Enter height (positive integer for drawing): ")
                w = get_positive_int("Enter width (positive integer for drawing): ")
            except (EOFError, KeyboardInterrupt):
                print("Exiting.")
                break

            rect = Rectangle(h, w)
            print(f"\nArea     : {rect.area():.2f}")
            print(f"Perimeter: {rect.perimeter():.2f}\n")
            print(rect.draw())
            print()

            try:
                if not ask_continue("Continue (y/n): "):
                    print("Goodbye.")
                    break
            except (EOFError, KeyboardInterrupt):
                print("Exiting.")
                break
    except Exception as e:
        print(f"An error occurred: {e}")
