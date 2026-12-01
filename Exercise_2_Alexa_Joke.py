from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
import random

filename = "randomJokes.txt"
jokes = []  #list of [setup, punchline]


#**************** File handling ****************
def load_jokes():
    try:
        with open(filename, "r", encoding="utf-8") as file_handler:
            lines = file_handler.readlines()
    except FileNotFoundError:
        messagebox.showerror("File not found", f"{filename} was not found.\nPut it in the same folder as this program.")
        return

    for line in lines:
        line = line.strip()
        #Each joke is "setup?punchline", so split at the first question mark
        if "?" in line:
            parts = line.split("?", 1)
            jokes.append([parts[0] + "?", parts[1].strip()])


#**************** Jokes ****************
def tell_joke():
    if len(jokes) == 0:
        messagebox.showerror("No jokes", "There are no jokes to tell.")
        return

    joke = random.choice(jokes)
    #Try not to show the same joke twice in a row
    if len(jokes) > 1:
        while joke[0] == setup_label.cget("text"):
            joke = random.choice(jokes)

    setup_label.config(text=joke[0])
    punchline.set(joke[1])  #saved for later, not shown yet
    punchline_label.config(text="")
    switch_to_frame(joke_frame)


def show_punchline():
    punchline_label.config(text=punchline.get())


def quit_app():
    answer = messagebox.askyesno("Quit", "Are you sure you want to quit?")
    if answer:
        root.destroy()


def switch_to_frame(frame):
    frame.tkraise()


#**************** Resizing ****************
def resize_backgrounds(event):
    #<Configure> runs for every widget, we only care when the main window changes size
    if event.widget != root:
        return
    w = event.width
    h = event.height
    if w == menu_bg_label.winfo_width() and h == menu_bg_label.winfo_height():
        return  #window was only moved, not resized

    #Stretch both background images to the new window size
    menu_img = ImageTk.PhotoImage(menu_original.resize((w, h)))
    menu_bg_label.config(image=menu_img)
    menu_bg_label.image = menu_img  #keep a reference so the image isn't deleted (slide 168)

    joke_img = ImageTk.PhotoImage(joke_original.resize((w, h)))
    joke_bg_label.config(image=joke_img)
    joke_bg_label.image = joke_img


#**************** Main window ****************
root = Tk()
root.title("Alexa tell me a Joke")
root.geometry("1200x675")
root.iconbitmap("Alexa_Logo.ico")
root.minsize(1100, 620)  #any smaller and the text starts covering the pictures

app_font = "Candara"
lavender = "#D2C7EF"  #same colour as the background images, so labels blend in
purple = "#9043CD"

button_style = {"font": (app_font, 15, "bold"), "bg": purple, "fg": "#FFFFFF",
                "activebackground": "#F5D352", "activeforeground": "#1A1A1A", "cursor": "hand2"}

punchline = StringVar()  #holds the punchline of the current joke

#Original background images, resized to fit the window in resize_backgrounds()
menu_original = Image.open("alexa1_bg.png")
joke_original = Image.open("alexa2_bg.png")

#**************** Main menu frame ****************
#relx and rely are fractions of the window (0.5 = middle), so everything moves with the window
menu_frame = Frame(root)
menu_frame.place(x=0, y=0, relwidth=1, relheight=1)

menu_bg_label = Label(menu_frame, bd=0)
menu_bg_label.place(x=0, y=0)

Label(menu_frame, text="Alexa, tell me a Joke", font=(app_font, 34, "bold"), bg=lavender, fg=purple).place(relx=0.67, rely=0.30, anchor=CENTER)
Label(menu_frame, text="Your pocket comedian, one joke at a time", font=(app_font, 15), bg=lavender, fg="#5B2A86").place(relx=0.67, rely=0.38, anchor=CENTER)
Button(menu_frame, text="Alexa tell me a Joke", command=tell_joke, **button_style).place(relx=0.67, rely=0.50, width=280, height=50, anchor=CENTER)
Button(menu_frame, text="Quit", command=quit_app, **button_style).place(relx=0.67, rely=0.60, width=280, height=50, anchor=CENTER)

#**************** Joke frame ****************
joke_frame = Frame(root)
joke_frame.place(x=0, y=0, relwidth=1, relheight=1)

joke_bg_label = Label(joke_frame, bd=0)
joke_bg_label.place(x=0, y=0)

Label(joke_frame, text="Here's one for you...", font=(app_font, 26, "bold"), bg=lavender, fg=purple).place(relx=0.5, rely=0.16, anchor=CENTER)

setup_label = Label(joke_frame, text="", font=(app_font, 20), bg=lavender, fg="#3D1D5C", wraplength=520)
setup_label.place(relx=0.5, rely=0.31, anchor=CENTER)

Button(joke_frame, text="Show Punchline", command=show_punchline, **button_style).place(relx=0.5, rely=0.44, width=220, height=45, anchor=CENTER)

punchline_label = Label(joke_frame, text="", font=(app_font, 20, "bold"), bg=lavender, fg=purple, wraplength=520)
punchline_label.place(relx=0.5, rely=0.58, anchor=CENTER)

Button(joke_frame, text="Next Joke", command=tell_joke, **button_style).place(relx=0.35, rely=0.74, width=160, height=45, anchor=CENTER)
Button(joke_frame, text="Main Menu", command=lambda: switch_to_frame(menu_frame), **button_style).place(relx=0.5, rely=0.74, width=160, height=45, anchor=CENTER)
Button(joke_frame, text="Quit", command=quit_app, **button_style).place(relx=0.65, rely=0.74, width=160, height=45, anchor=CENTER)

#**************** Start ****************
root.bind("<Configure>", resize_backgrounds)
load_jokes()
switch_to_frame(menu_frame)
root.mainloop()