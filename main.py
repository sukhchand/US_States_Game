import turtle
import pandas as pd

screen = turtle.Screen()
screen.setup(width=1000, height=600)
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

df = pd.read_csv("50_states.csv")
guessed_states = []

while len(guessed_states) < 50:
    answer = turtle.textinput(title=f"{guessed_states}/50 States Correct", prompt="What's another state's name?").title()
    if answer.lower() == "exit":
        missing_states = []
        for state in df.state.to_list():
            if state not in guessed_states:
                missing_states.append(state)
        new_dataframe = pd.DataFrame(missing_states)
        new_dataframe.to_csv("states_to_learn.csv")
        break
    if answer in df["state"].values:
        guessed_states.append(answer)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = df[df.state == answer]
        t.goto(state_data.x.item(),state_data.y.item())
        t.write(answer)

# screen.exitonclick()

