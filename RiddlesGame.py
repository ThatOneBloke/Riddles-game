from tkinter import *
import random
from tkinter import messagebox
window = Tk()
window.geometry("600x600")
window.title("Jumble game")

Riddles = {"what gets taller the younger it is, and shorter the older?" : "candle", "what has a hand and face" : "clock", "what gets wet when it dries?" : "towel", "what is hot and cold at the same time?" : "dry ice", "what has keys that open no lock?" : "piano"}

total = 0
score = 0
riddleList = list(Riddles.keys())
currentRiddle = random.choice(riddleList)

def checkAnswer():
    global score, total, riddleList, currentRiddle
    guess = str(wordEntry.get())
    correctAnswer = Riddles[currentRiddle]
    if guess == correctAnswer:
        total += 1
        score += 1
        messagebox.showinfo("Congratulations!", "You have gotten the correct answer.")
        currentRiddle = random.choice(riddleList)
    else:
        total += 1
        messagebox.showinfo("Sorry!", "That is incorrect. Please try again.")
        currentRiddle = random.choice(riddleList)
    jumbledWord.config(text = currentRiddle)
    Scoreboard.config(text = str(score) + "/" + str(total))

def retryWord():
    global currentRiddle
    currentRiddle = random.choice(riddleList)
    jumbledWord.config(text = currentRiddle)

Title = Label(window, text = "Jumbled words game", bg = "black", fg = "white", font = ("Ariel", 30))
jumbledWord = Label(window, text = currentRiddle, fg = "blue", font = ("Ariel", 15))
Scoreboard = Label(window, text = str(score) + "/" + str(total), fg = "blue", font = ("Ariel", 15))
wordEntry = Entry(window)
answerbutton = Button(window, text = "Check", bg = "blue", fg = "white", command = checkAnswer)
retrybutton = Button(window, text = "Retry", bg = "blue", fg = "white", command = retryWord)

Title.place(x = 140, y = 100)
jumbledWord.place(x = 150, y = 200)
Scoreboard.place(x = 50, y = 400)
wordEntry.place(x = 249, y = 300)
answerbutton.place(x = 290, y = 350)
retrybutton.place(x = 293, y = 400)

window.mainloop()