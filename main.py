import turtle, pandas

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

text = turtle.Turtle()
text.hideturtle()
text.penup()

data = pandas.read_csv("50_states.csv")
state_names = data.state.to_list()
correct_guesses = []



guessed_states = 0
while guessed_states < 50:
    guess = turtle.textinput(title=f"{guessed_states}/50 States Correct", prompt="What's another state name?")

    if guess.title() == "Exit":
        break

    if guess.title() in state_names and guess.title() not in correct_guesses:
        state = guess.title()
        correct_guesses.append(state)
        guessed_states += 1
        state_row = data[data.state == state]
        x = int(state_row['x'].item())
        y = int(state_row['y'].item())
        text.goto(x,y)
        text.write(state)

unguessed_states = []
for state in state_names:
    if state not in correct_guesses:
        unguessed_states.append(state)

pandas.DataFrame(unguessed_states).to_csv("states_to_learn.csv")




