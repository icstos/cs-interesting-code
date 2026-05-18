import turtle as t


def draw_a_love():
    t.pensize(2)
    t.pencolor("red")
    t.left(45)
    t.fd(200)
    t.circle(100, 180)
    t.right(90)
    t.circle(100, 180)
    t.fd(200)
    t.done()


if __name__ == '__main__':
    draw_a_love()
