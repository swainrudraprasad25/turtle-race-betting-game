from turtle import Turtle,Screen

import random
screen=Screen()
colors=["red","green","blue","purple","pink"]
screen.setup(width=600,height=400)
bet=screen.textinput(title="make a bet!who will win the race?",prompt="which turtle will win the race?")
print(f"You chose {bet}")

is_game_on=False
height=[-70,-40,-10,20,50]
turtle_list=[]
for i in range(5):
    turtle_name=Turtle("turtle")
    turtle_name.color(colors[i])
    turtle_name.penup()
    turtle_name.goto(x=-280,y=height[i])
    turtle_list.append(turtle_name)
if bet:
    is_game_on=True
while is_game_on:
    for turtle in turtle_list:
        if turtle.xcor()>=280:
            is_game_on=False
            winning_color=turtle.pencolor()
            if winning_color==bet:
                print(f"you win!the {winning_color} turtle wins! ")
            else:
                print(f"you lose! the {winning_color} turtle wins! ")

        distance=random.randint(1,10)
        turtle.forward(distance)

