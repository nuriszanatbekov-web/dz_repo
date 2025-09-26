import turtle

# Терезе орнотуу
screen = turtle.Screen()
screen.title("Башкарылуучу оюн")
screen.bgcolor("white")
screen.setup(width=600, height=600)

# Топ түзүү
ball = turtle.Turtle()
ball.shape("circle")
ball.color("blue")
ball.penup()
ball.speed(0)

# Кыймыл ылдамдыгы
speed = 20

# Функциялар
def go_left():
    x = ball.xcor()
    ball.setx(x - speed)

def go_right():
    x = ball.xcor()
    ball.setx(x + speed)

def go_up():
    y = ball.ycor()
    ball.sety(y + speed)

def go_down():
    y = ball.ycor()
    ball.sety(y - speed)

# Баскычтарга байлоо
screen.listen()
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")

# Негизги цикл
screen.mainloop()
