import math

try:
    import turtle
    TURTLE_AVAILABLE = True
except ImportError:
    TURTLE_AVAILABLE = False

COLOR_MAP = {
    'black': 'black',
    'white': 'white',
    'red': 'red',
    'green': 'green',
    'blue': 'blue',
    'yellow': 'yellow',
    'orange': 'orange',
    'purple': 'purple',
    'pink': 'pink',
    'brown': 'brown',
    'gray': 'gray',
}


class Shape:
    def __init__(self, color: str):
        self.color = color

    def draw(self):
        raise NotImplementedError("Draw method must be implemented by subclasses")

    def description(self) -> str:
        return f"{self.__class__.__name__} (color={self.color})"


class Circle(Shape):
    def __init__(self, radius: float, color: str):
        super().__init__(color)
        self.radius = radius

    def draw(self):
        print(f"Generating {self.description()} with radius {self.radius}")
        if TURTLE_AVAILABLE:
            self._draw_with_turtle()
        else:
            self._draw_ascii()

    def _draw_with_turtle(self):
        screen = turtle.Screen()
        screen.title("Circle Generator")
        drawer = turtle.Turtle()
        drawer.color(self.color)
        drawer.pensize(3)
        drawer.speed(2)
        drawer.penup()
        drawer.goto(0, -self.radius)
        drawer.pendown()
        drawer.circle(self.radius)
        drawer.hideturtle()
        screen.mainloop()

    def _draw_ascii(self):
        size = int(max(6, self.radius / 2))
        print("""
        ASCII Circle Approximation:
        """)
        for y in range(-size, size + 1):
            row = ''
            for x in range(-size, size + 1):
                if abs(math.sqrt(x * x + y * y) - size) < 1.5:
                    row += '*'
                else:
                    row += ' '
            print(row)


class Square(Shape):
    def __init__(self, size: float, color: str):
        super().__init__(color)
        self.size = size

    def draw(self):
        print(f"Generating {self.description()} with size {self.size}")
        if TURTLE_AVAILABLE:
            self._draw_with_turtle()
        else:
            self._draw_ascii()

    def _draw_with_turtle(self):
        screen = turtle.Screen()
        screen.title("Square Generator")
        drawer = turtle.Turtle()
        drawer.color(self.color)
        drawer.pensize(3)
        drawer.speed(2)
        half = self.size / 2
        drawer.penup()
        drawer.goto(-half, -half)
        drawer.pendown()
        for _ in range(4):
            drawer.forward(self.size)
            drawer.left(90)
        drawer.hideturtle()
        screen.mainloop()

    def _draw_ascii(self):
        size = max(2, int(self.size))
        print("""
        ASCII Square:
        """)
        for row in range(size):
            if row == 0 or row == size - 1:
                print('*' * size)
            else:
                print('*' + ' ' * (size - 2) + '*')


class Octagon(Shape):
    def __init__(self, size: float, color: str):
        super().__init__(color)
        self.size = size

    def draw(self):
        print(f"Generating {self.description()} with size {self.size}")
        if TURTLE_AVAILABLE:
            self._draw_with_turtle()
        else:
            self._draw_ascii()

    def _draw_with_turtle(self):
        screen = turtle.Screen()
        screen.title("Octagon Generator")
        drawer = turtle.Turtle()
        drawer.color(self.color)
        drawer.pensize(3)
        drawer.speed(2)
        drawer.penup()
        drawer.goto(-self.size / 2, 0)
        drawer.pendown()
        for _ in range(8):
            drawer.forward(self.size)
            drawer.left(45)
        drawer.hideturtle()
        screen.mainloop()

    def _draw_ascii(self):
        size = max(3, int(self.size))
        print("""
        ASCII Octagon approximation:
        """)
        border = '*' * size
        print(' ' * 2 + border)
        for _ in range(size - 2):
            print(' ' + '*' + ' ' * (size - 4) + '*')
        print(border)


def get_color_input() -> str:
    color = input("Enter a color name (red, blue, green, etc.): ").strip().lower()
    return COLOR_MAP.get(color, color)


def get_positive_number(prompt: str) -> float:
    while True:
        value = input(prompt).strip()
        try:
            number = float(value)
            if number > 0:
                return number
            print("Please enter a positive number.")
        except ValueError:
            print("Invalid number. Please try again.")


def choose_shape() -> Shape:
    while True:
        choice = input("Choose a shape to draw (circle, square, octagon): ").strip().lower()
        if choice == 'circle':
            radius = get_positive_number("Enter the circle radius: ")
            color = get_color_input()
            return Circle(radius, color)
        if choice == 'square':
            size = get_positive_number("Enter the square size: ")
            color = get_color_input()
            return Square(size, color)
        if choice == 'octagon':
            size = get_positive_number("Enter the octagon size: ")
            color = get_color_input()
            return Octagon(size, color)
        print("Invalid shape selection. Please choose circle, square, or octagon.")


def main() -> None:
    print("Welcome to the Shape Generator!")
    print("You can draw a circle, square, or octagon.")

    while True:
        shape = choose_shape()
        shape.draw()

        again = input("Do you want to draw another shape? (y/n): ").strip().lower()
        if again != 'y':
            print("Thank you for using the Shape Generator.")
            break


if __name__ == '__main__':
    main()
