import turtle
t= turtle.Turtle()
turtle.bgcolor("Black")
t.speed(0)
colors = ["red","yellow","Blue","Green","purple","orange"]
for i in range(300):
    t.pencolor(colors[i% 6])
    t.forward(i * 2)
    t.right(62)
turtle.done()