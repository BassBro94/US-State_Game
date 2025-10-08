import turtle
import pandas
import time

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
data_list = data.values.tolist()

states_dict = {}
for i in range (len(data_list)):
    states_dict[(data_list[i][0])] = [data_list[i][1], data_list[i][2]]

game_is_running = True
states_answered = []

answer_state = (screen.textinput(title="Guess a State", prompt="What is another state's name?")).title()
correct_answers = 0
guesses = 0

while guesses < 50:
    time.sleep(1)
    screen.update()
    if len(states_answered) == 50:
        congrats = turtle.Turtle()
        congrats.hideturtle()
        congrats.penup()
        congrats.write("WELL DONE!", align="center", font=("Courier", 40, "normal"))
        break

    if answer_state == "Exit":
        states_not_answered = [state for state in states_dict.keys() if state not in states_answered]

        df = pandas.DataFrame({"States you missed:": states_not_answered})
        df.to_csv("states_to_learn.csv")
        break

    if answer_state in states_dict.keys() and answer_state not in states_answered:
        state_name = turtle.Turtle()
        state_name.hideturtle()
        state_name.penup()
        state_name.goto(states_dict[answer_state][0], states_dict[answer_state][1])
        state_name.write(answer_state)
        states_answered.append(answer_state)
        correct_answers += 1

    guesses += 1

    answer_state = (screen.textinput(title=f"{correct_answers}/50 States correct", prompt="What is another state's name?")).title()


