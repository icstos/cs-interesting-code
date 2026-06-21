import math
import random
import turtle


def setup_canvas() -> turtle.Turtle:
    screen = turtle.Screen()
    screen.bgcolor(0.5, 0.5, 0.5)
    screen.tracer(0, 0)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()
    t.backward(100)
    t.left(90)
    t.backward(300)
    return t


def draw_leaf(t: turtle.Turtle) -> None:
    t.right(90)
    shade = math.cos(math.radians(t.heading() - 45)) / 4 + 0.5
    t.pencolor(shade, shade * 0.8, shade * 0.8)
    t.circle(3)
    t.left(90)


def draw_falling_leaf(t: turtle.Turtle) -> None:
    original_heading = t.heading()
    drift_angle = random.random() * 80 - 40
    t.penup()
    t.setheading(drift_angle)

    distance = int(
        800 * random.random() * 0.5
        + 400 * random.random() * 0.3
        + 200 * random.random() * 0.2
    )
    t.forward(distance)
    t.pendown()

    t.right(90)
    shade = math.cos(math.radians(t.heading() - 45)) / 4 + 0.5
    t.pencolor(shade * 0.5 + 0.5, 0.4 + shade * 0.4, 0.4 + shade * 0.4)
    t.circle(2)
    t.left(90)

    t.penup()
    t.setheading(drift_angle)
    t.backward(distance)
    t.setheading(original_heading)


def draw_branch(t: turtle.Turtle, depth: int, length: float) -> None:
    rnd = random.random
    cos = math.cos
    radians = math.radians

    t.pendown()
    shadow = cos(radians(t.heading() + 45)) / 8 + 0.25
    t.pencolor(shadow, shadow, shadow)
    t.pensize(int(max(depth / 3, 1)))
    t.forward(length)

    if depth > 0:
        right_angle = rnd() * 15 + 10
        left_angle = rnd() * 15 + 10
        next_length = length * (rnd() * 0.25 + 0.7)

        t.right(right_angle)
        draw_branch(t, depth - 1, next_length)

        t.left(right_angle + left_angle)
        draw_branch(t, depth - 1, next_length)

        t.right(left_angle)
    else:
        draw_leaf(t)
        if rnd() > 0.7:
            draw_falling_leaf(t)

    t.penup()
    t.backward(length)


def main() -> None:
    t = setup_canvas()
    draw_branch(t, depth=12, length=100)
    t.getscreen().update()
    turtle.done()


if __name__ == "__main__":
    main()
