import turtle
import math
import random

# Screen setup
screen = turtle.Screen()
screen.setup(900, 750)
screen.bgcolor("#080817")
screen.title("Glowing Red Rose 🌹")
screen.tracer(1)

# Drawing turtle
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(4)

def bezier(p0, p1, p2, p3, steps=18):
    points = []
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        x = (u**3*p0[0] + 3*u**2*t*p1[0]
             + 3*u*t**2*p2[0] + t**3*p3[0])
        y = (u**3*p0[1] + 3*u**2*t*p1[1]
             + 3*u*t**2*p2[1] + t**3*p3[1])
        points.append((x, y))
    return points

def draw_petal(angle, length, width, color):
    a = math.radians(angle)

    def rotate(point):
        x, y = point
        return (
            x * math.cos(a) + y * math.sin(a),
            -x * math.sin(a) + y * math.cos(a)
        )

    left = bezier(
        (0, 0), (-width, length * 0.25),
        (-width, length * 0.78), (0, length)
    )

    right = bezier(
        (0, length), (width, length * 0.78),
        (width, length * 0.25), (0, 0)
    )

    points = [rotate(p) for p in left + right[1:]]

    pen.penup()
    pen.goto(points[0])
    pen.pendown()
    pen.color("#FF7189", color)
    pen.begin_fill()

    for point in points[1:]:
        pen.goto(point)

    pen.goto(points[0])
    pen.end_fill()

# Outer rose petals
outer_colors = [
    "#8B001B", "#B00029", "#C90035",
    "#A00025", "#D41445", "#970020"
]

for i in range(10):
    draw_petal(
        i * 36, 205, 76,
        outer_colors[i % len(outer_colors)]
    )

# Middle petals
middle_colors = [
    "#D60035", "#E51B4B", "#BD0030", "#F02A54"
]

for i in range(9):
    draw_petal(
        i * 40 + 15, 155, 63,
        middle_colors[i % len(middle_colors)]
    )

# Inner petals
for i in range(7):
    draw_petal(i * 51, 100, 43, "#F52B55")

# Rose center
pen.penup()
pen.goto(0, 0)
pen.dot(42, "#FF315B")
pen.goto(0, 0)
pen.dot(22, "#FF8095")
pen.goto(0, 0)
pen.dot(9, "#FFD0D9")

# Stem
pen.penup()
pen.goto(0, -8)
pen.pensize(9)
pen.color("#176B35")
pen.setheading(270)
pen.pendown()
pen.forward(260)

# Leaves
def draw_leaf(angle):
    pen.penup()
    pen.goto(0, -150)
    pen.setheading(angle)
    pen.color("#36C66A")
    pen.pensize(2)
    pen.pendown()
    pen.begin_fill()
    pen.circle(48, 65)
    pen.left(115)
    pen.circle(48, 65)
    pen.end_fill()

    pen.penup()
    pen.goto(0, -150)
    pen.setheading(angle)
    pen.pendown()
    pen.color("#8BF5A2")
    pen.circle(48, 32)

draw_leaf(45)
draw_leaf(135)

# Birthday text
pen.penup()
pen.goto(0, 285)
pen.color("#FFD6E0")
pen.write(
    "A BEAUTIFUL RED ROSE",
    align="center",
    font=("Arial", 24, "bold")
)

pen.goto(0, -325)
pen.color("#FFB6C8")
pen.write(
    "Made with Python ❤️",
    align="center",
    font=("Arial", 18, "italic")
)

# Sparkle animation
spark = turtle.Turtle()
spark.hideturtle()
spark.speed(0)
spark.penup()

sparkle_positions = [
    (random.randint(-330, 330), random.randint(-260, 260))
    for _ in range(45)
]

def animate():
    spark.clear()

    for x, y in sparkle_positions:
        size = random.randint(2, 8)
        spark.goto(x, y)

        if random.random() > 0.35:
            spark.dot(size, random.choice([
                "#FFFFFF", "#FFD700",
                "#FFB6C8", "#FF6688"
            ]))

    screen.update()
    screen.ontimer(animate, 180)

animate()
turtle.done()