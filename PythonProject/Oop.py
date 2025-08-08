from turtle import randint, Turtle

pen = Turtle
for i in range (4):
    r =randint(0, 255)
    g = randint(0, 255)
    b = randint(0, 255)
    color1(r/255,g/255,b/255)

    x = randint(-200,200)
    y = randint(-200,200)
    pen.up()
    pen.goto(x,y)
    pen.down()

    pen.color(color)
    pen.begin_fill()
    for i in range(4):
        pen.forward(100)
        pen.right(90)
        pen.end_fill()
done()



