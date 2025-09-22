# CODE TO COPY
#   a117_traversing_turtles.py
#   Add code to make turtles move in a circle and change colors.
import turtle as trtl

# create an empty list of turtles
my_turtles = []

# use interesting shapes and colors
turtle_shapes = ["arrow", "turtle", "circle", "square", "triangle", "classic","arrow", "turtle", "circle", "square", "triangle", "classic","arrow", "turtle", "circle", "square", "triangle", "classic"]
turtle_colors = ["red", "blue", "green", "orange", "purple", "gold","red", "blue", "green", "orange", "purple", "gold","red", "blue", "green", "orange", "purple", "gold"]

for s in turtle_shapes:
  t = trtl.Turtle(shape=s)
  new_color = turtle_colors.pop()
  t.fillcolor(new_color)
  t.color(new_color)
  t.pensize(20)
  my_turtles.append(t)

#  sets the starting position values
startx = 0
starty = 0
startdi = 0
distance = 0

# goes to starting position and points in a 45 deg. angle
for t in my_turtles:
  t.penup()
  t.goto(startx, starty)
  t.seth(startdi)
  t.right(30)     
  t.forward(50+distance)
  t.pendown()

#	increases the start y and x by 50
  startx = t.xcor()
  starty = t.ycor()
  startdi = t.heading()
  distance = distance + 5

wn = trtl.Screen()
wn.mainloop()