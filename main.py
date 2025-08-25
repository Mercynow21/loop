import turtle

# Create a turtle named "pen"
pen = turtle.Turtle()
pen.speed(0)  # Make it super fast!

# List of colors for the rainbow
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

# Draw a spiral with 50 loops
for i in range(50):
    pen.color(colors[i % 6])      # Change color every loop
    pen.forward(i * 5)            # Go forward a bit farther each time
    pen.right(45)                 # Turn right to make the spiral shape

# Keep the window open
turtle.done()