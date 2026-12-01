from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
import winsound
import random

#**************** Quiz state ****************
#Stored in a dictionary so the functions can change these values
state = {
    "level": "Easy",
    "score": 0,
    "count": 0,
    "attempt": 1,
    "answer": "",
    "playing": False,
}

CARD = "#F4E9E0"  #matches the card colour in the background picture


#**************** Functions ****************
def switch_to_frame(frame):
    frame.tkraise()


def displayMenu():
    switch_to_frame(Main_Menu)


def change_level():
    #Easy -> Moderate -> Advanced -> back to Easy
    if state["level"] == "Easy":
        state["level"] = "Moderate"
    elif state["level"] == "Moderate":
        state["level"] = "Advanced"
    else:
        state["level"] = "Easy"
    diff_btn.config(text=f"Difficulty: {state['level']}")


def instructions():
    messagebox.showinfo(
        "Instructions",
        "1. Choose a difficulty (Easy, Moderate or Advanced).\n"
        "2. Press Play - each quiz has 10 questions.\n"
        "3. Type your answer and press Submit or Enter.\n"
        "4. First try = 10 points, second try = 5 points.",
    )


def randomInt(level):
    #Easy = 1 digit, Moderate = 2 digits, Advanced = 4 digits
    if level == "Easy":
        low, high = 1, 9
    elif level == "Moderate":
        low, high = 10, 99
    else:
        low, high = 1000, 9999
    return random.randint(low, high)


def decideOperation():
    return random.choice(["+", "-"])


def displayProblem(a, op, b):
    number_label.config(text=f"Question {state['count']} of 10")
    question_label.config(text=f"{a} {op} {b} =")
    answer_entry.delete(0, END)
    answer_entry.focus()


def isCorrect(given, correct, attempt):
    #Returns True if the answer is right, False if not
    if given == correct:
        winsound.Beep(1000, 200)  #high beep for correct
        if attempt == 1:
            feedback_label.config(text="Correct! +10 points", fg="green")
        else:
            feedback_label.config(text="Correct! +5 points", fg="green")
        return True
    winsound.Beep(300, 500)  #low beep for wrong
    if attempt == 1:
        feedback_label.config(text="Wrong! Try again.", fg="red")
    else:
        feedback_label.config(text=f"Wrong! The answer was {correct}", fg="red")
    return False


def next_question():
    state["count"] += 1

    #After 10 questions the quiz is over
    if state["count"] > 10:
        displayResults()
        return

    #Make a new random sum
    level = state["level"]
    a = randomInt(level)
    b = randomInt(level)
    op = decideOperation()

    if op == "+":
        state["answer"] = str(a + b)
    else:
        state["answer"] = str(a - b)

    state["attempt"] = 1
    displayProblem(a, op, b)


def check_input(text):
    #Only lets digits into the answer box, and a "-" at the start for negative answers
    for i in range(len(text)):
        entry = text[i]
        if entry == "-":
            if i != 0:
                return False
        elif entry not in "0123456789":
            return False
    return True


def submit():
    #Stops Enter from doing anything when there is no question on screen
    if not state["playing"]:
        return

    given = answer_entry.get()

    #Empty box or just "-" doesn't count as a try
    if given == "" or given == "-":
        feedback_label.config(text="Please enter a valid number", fg="red")
        return

    if isCorrect(given, state["answer"], state["attempt"]):
        if state["attempt"] == 1:
            state["score"] += 10
        else:
            state["score"] += 5
        score_label.config(text=f"Score: {state['score']}")
        next_question()
    else:
        if state["attempt"] == 1:
            #second chance at the same question
            state["attempt"] = 2
            answer_entry.delete(0, END)
        else:
            next_question()


def back_to_menu():
    #Lets the user leave halfway through, but checks first because the score is lost
    answer = messagebox.askyesno("Leave quiz", "Go back to the main menu?\nYour score for this quiz will be lost.")
    if answer:
        state["playing"] = False
        displayMenu()


def start_quiz():
    state["score"] = 0
    state["count"] = 0
    state["playing"] = True
    score_label.config(text="Score: 0")
    feedback_label.config(text="")
    next_question()
    switch_to_frame(Quiz_Frame)


def displayResults():
    state["playing"] = False
    score = state["score"]

    #Score is out of 100
    if score > 90:
        rank = "A+"
    elif score >= 80:
        rank = "A"
    elif score >= 70:
        rank = "B"
    elif score >= 60:
        rank = "C"
    elif score >= 50:
        rank = "D"
    else:
        rank = "F"

    result_label.config(text=f"Your score: {score} / 100")
    rank_label.config(text=f"Rank: {rank}")
    switch_to_frame(Results_Frame)


#**************** GUI ****************
root = Tk()
root.geometry("1920x1080")
root.title("Math Quiz")
root.iconbitmap("Math_Quiz_Logo.ico")

#Background picture, resized to fit the window
pic = Image.open("Math_Quiz_bg.jpg")
pic = pic.resize((1920, 1080))
img = ImageTk.PhotoImage(pic)

#Same look for all the big buttons
btn_style = {
    "font": ("Comic Sans MS", 26, "bold"),
    "borderwidth": 0,
    "highlightthickness": 0,
    "cursor": "hand2",
}

#**************** Frame 1: Main menu ****************
Main_Menu = Frame(root)
Main_Menu.place(x=0, y=0, relwidth=1, relheight=1)

Label(Main_Menu, image=img).place(x=0, y=0, relwidth=1, relheight=1)

Label(
    Main_Menu,
    text="Mathematics Quiz",
    font=("Comic Sans MS", 67, "bold"),
    fg="#E1A54C",
    bg=CARD,
).place(x=350, y=250)

play_btn = Button(
    Main_Menu,
    text="Play",
    bg="#E1A54C",
    fg="#FFFFFF",
    activebackground="#CC923B",
    activeforeground="#FFFFFF",
    command=start_quiz,
    **btn_style,
)
play_btn.place(relx=0.5, rely=0.47, relwidth=0.30, relheight=0.075, anchor="center")

diff_btn = Button(
    Main_Menu,
    text="Difficulty: Easy",
    bg="#D49B92",
    fg="#FFFFFF",
    activebackground="#BE857C",
    activeforeground="#FFFFFF",
    command=change_level,
    **btn_style,
)
diff_btn.place(relx=0.5, rely=0.58, relwidth=0.30, relheight=0.075, anchor="center")

inst_btn = Button(
    Main_Menu,
    text="Instructions",
    bg="#E6C3BA",
    fg="#5C403B",
    activebackground="#D49B92",
    activeforeground="#FFFFFF",
    command=instructions,
    **btn_style,
)
inst_btn.place(relx=0.5, rely=0.69, relwidth=0.30, relheight=0.075, anchor="center")

#**************** Frame 2: Quiz ****************
Quiz_Frame = Frame(root)
Quiz_Frame.place(x=0, y=0, relwidth=1, relheight=1)

Label(Quiz_Frame, image=img).place(x=0, y=0, relwidth=1, relheight=1)

number_label = Label(
    Quiz_Frame, text="", font=("Comic Sans MS", 30, "bold"), fg="#D49B92", bg=CARD
)
number_label.place(relx=0.5, rely=0.28, anchor=CENTER)

question_label = Label(
    Quiz_Frame, text="", font=("Comic Sans MS", 67, "bold"), fg="#E1A54C", bg=CARD
)
question_label.place(relx=0.5, rely=0.40, anchor=CENTER)

#check_input runs on every key press, %P is what the box would contain after that key
input_checker = (root.register(check_input), "%P")

answer_entry = Entry(
    Quiz_Frame,
    font=("Comic Sans MS", 30),
    justify=CENTER,
    bg="#FFFFFF",
    fg="#5C403B",
    validate="key",
    validatecommand=input_checker,
)
answer_entry.place(relx=0.5, rely=0.52, relwidth=0.2, relheight=0.07, anchor=CENTER)

#Enter works the same as the Submit button
answer_entry.bind("<Return>", lambda event: submit())

submit_btn = Button(
    Quiz_Frame,
    text="Submit",
    bg="#E1A54C",
    fg="#FFFFFF",
    activebackground="#CC923B",
    activeforeground="#FFFFFF",
    command=submit,
    **btn_style,
)
submit_btn.place(relx=0.5, rely=0.62, relwidth=0.2, relheight=0.07, anchor=CENTER)

feedback_label = Label(Quiz_Frame, text="", font=("Comic Sans MS", 24, "bold"), bg=CARD)
feedback_label.place(relx=0.5, rely=0.71, anchor=CENTER)

score_label = Label(
    Quiz_Frame,
    text="Score: 0",
    font=("Comic Sans MS", 24, "bold"),
    fg="#5C403B",
    bg=CARD,
)
score_label.place(relx=0.5, rely=0.78, anchor=CENTER)

menu_btn = Button(
    Quiz_Frame,
    text="Main Menu",
    bg="#E6C3BA",
    fg="#5C403B",
    activebackground="#D49B92",
    activeforeground="#FFFFFF",
    command=back_to_menu,
    **btn_style,
)
menu_btn.place(relx=0.5, rely=0.87, relwidth=0.2, relheight=0.07, anchor=CENTER)

#**************** Frame 3: Results ****************
Results_Frame = Frame(root)
Results_Frame.place(x=0, y=0, relwidth=1, relheight=1)

Label(Results_Frame, image=img).place(x=0, y=0, relwidth=1, relheight=1)

Label(
    Results_Frame,
    text="Quiz Finished!",
    font=("Comic Sans MS", 67, "bold"),
    fg="#E1A54C",
    bg=CARD,
).place(relx=0.5, rely=0.3, anchor=CENTER)

result_label = Label(
    Results_Frame, text="", font=("Comic Sans MS", 36, "bold"), fg="#5C403B", bg=CARD
)
result_label.place(relx=0.5, rely=0.43, anchor=CENTER)

rank_label = Label(
    Results_Frame, text="", font=("Comic Sans MS", 36, "bold"), fg="#D49B92", bg=CARD
)
rank_label.place(relx=0.5, rely=0.52, anchor=CENTER)

Label(
    Results_Frame,
    text="Would you like to play again?",
    font=("Comic Sans MS", 22, "bold"),
    fg="#5C403B",
    bg=CARD,
).place(relx=0.5, rely=0.60, anchor=CENTER)

again_btn = Button(
    Results_Frame,
    text="Play Again",
    bg="#E1A54C",
    fg="#FFFFFF",
    activebackground="#CC923B",
    activeforeground="#FFFFFF",
    command=displayMenu,
    **btn_style,
)
again_btn.place(relx=0.5, rely=0.69, relwidth=0.30, relheight=0.075, anchor=CENTER)

#Start on the main menu
displayMenu()
root.mainloop()