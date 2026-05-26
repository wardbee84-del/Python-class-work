import turtle

screen = turtle.Screen()
screen.title("My Python Turtle")

bee= turtle.Turtle()
bee.shape("turtle")
bee.speed(2)
bee.forward(150)
bee.right(90)
bee.forward(150)
bee.right(90)
bee.forward(150)
bee.right(90)
bee.forward(150)



#Create a square



turtle.done()

def shape(size, side):
    angle = 360/side
    for i in range(side):    
        bee.forward(size)
        bee.right(angle)


bee.write("This is a shape with 8 sides", font=("Arial", 16, "normal"))