from tkinter import *
import random
from tkinter import ttk

root= Tk()
root.title("Rock Paper Scissors Game")
root.geometry("600x700")

title_label = Label(root, text="Rock Paper Scissors Game", font= ("Calibri", 26))
title_label.pack(pady=10)

root.config(bg="white")

#Label asks for name and displays a text box below.
entry_label = Label(root, text="What do you want to be called in this game?", font= ("Calibri", 12), bg="white")
entry_label.pack(pady=10)
entry = Entry(root, width=20)
entry.pack()

#Label telling the user to click a button below to choose.
choose_label = Label(root, text="Click the rock, paper, or scissors button to choose.", font= ("Calibri", 12), bg="white")
choose_label.pack(pady=10)


#Assigns rock, paper, and scissors to its respective images
rock = PhotoImage(file="images/image1.png")
paper = PhotoImage(file="images/image2.png")
scissors = PhotoImage(file="images/image3.png")

#List that contains the possible options
list = [rock, paper, scissors]

#Computer will automatically select rock when program is run.
computer = 0

#Displays the computer's choice between rock, paper, and scissors
label = Label(root, image=list[computer])
label.pack(pady=10)



#Function for when rock is chosen. This function will compare rock to what the computer randomly selected.
def rock():
    user_name=entry.get()
    computer = random.randint(0,2)
    label.config(image=list[computer])
    choice=0
    if choice==0:
        if computer==0:
            result_label.config(text="Draw!")
            user_pick.config(text=f"{user_name} chose rock")
            computer_pick.config(text="Computer chose rock")
        elif computer==1:
            result_label.config(text="Computer Wins!")
            user_pick.config(text=f"{user_name} chose rock")
            computer_pick.config(text="Computer chose paper")
        elif computer==2:
            result_label.config(text=f"{user_name} Wins!")
            user_pick.config(text=f"{user_name} chose rock")
            computer_pick.config(text="Computer chose scissors")
    play_again.config(text="Do you want another round? Type 'Yes' or 'No' below and click 'Enter'.")
    
#Function for when paper is chosen. This function will compare paper to what the computer randomly selected.
def paper():
    user_name=entry.get()
    computer = random.randint(0,2)
    label.config(image=list[computer])
    choice=1
    if choice==1:
        if computer==1:
            result_label.config(text="Draw!")
            user_pick.config(text=f"{user_name} chose paper")
            computer_pick.config(text="Computer chose paper")
        elif computer==0:
            result_label.config(text=f"{user_name} Wins!")
            user_pick.config(text=f"{user_name} chose paper")
            computer_pick.config(text="Computer chose rock")
        elif computer==2:
            result_label.config(text="Computer Wins!")
            user_pick.config(text=f"{user_name} chose paper")
            computer_pick.config(text="Computer chose scissors")
    play_again.config(text="Do you want another round? Type 'Yes' or 'No' below and click 'Enter'.")
    
#Function for when scissors is chosen. This function will compare scissors to what the computer randomly selected.
def scissors():
    user_name=entry.get()
    computer = random.randint(0,2)
    label.config(image=list[computer])
    choice=2
    if choice==2:
        if computer==2:
            result_label.config(text="Draw!")
            user_pick.config(text=f"{user_name} chose scissors")
            computer_pick.config(text="Computer chose scissors")
        elif computer==0:
            result_label.config(text="Computer Wins!")
            user_pick.config(text=f"{user_name} chose scissors")
            computer_pick.config(text="Computer chose rock")
        elif computer==1:
            result_label.config(text=f"{user_name} Wins!")
            user_pick.config(text=f"{user_name} chose scissors")
            computer_pick.config(text="Computer chose paper")
    play_again.config(text="Do you want another round? Type 'Yes' or 'No' below and click 'Enter'.")
    
    
    
#Function that will either display a message or quit the game depending on what is written is the text box.
def enter():
    if pa.get()=="Yes":
        con.config(text="Choose rock, paper, or scissors!")
    elif pa.get()=="No":
        root.destroy()
        
#Label that displays the user's choice.
user_pick = Label(root, text="", bg="blue", fg="white", font= ("Calibri", 12))
user_pick.pack()

#Label that displays the computer's choice.
computer_pick = Label(root, text="", bg="red", fg="white", font= ("Calibri", 12))
computer_pick.pack()

#Displays the winner
result_label = Label(root, text="", bg="gold", font= ("Calibri", 20))
result_label.pack(pady=5)

#Continue label that shows up if the player wants to play another round. It askes the player to choose rock, paper, or scissors.
con = Label(root, text="", bg="white", font= ("Calibri", 12))
con.pack(pady=15)

#Label that shows up after a round asking if the player wants to play another round
play_again = Label(root, text="", bg="white", font= ("Calibri", 12))
play_again.pack(pady=5)

#Entry box is displayed
pa = Entry(root, width=20)
pa.pack(padx=7, pady=5)

#Enter button that when clicked will evaluate the enter function.
enter_btn = Button(root, text="Enter", command=enter, font= ("Calibri", 12))
enter_btn.pack()
    

#Displays the rock button with its image as well as the function for rock
rock_btn = PhotoImage(file="images/image1.png")
rb = Button(root, image=rock_btn, command=rock)
rb.pack(side=LEFT, padx=45)

#Displays the paper button with its image as well as the function for paper
paper_btn = PhotoImage(file="images/image2.png")
pb = Button(root, image=paper_btn, command=paper)
pb.pack(side=LEFT, padx=45)

#Displays the scissors button with its image as well as the function for scissors
scissors_btn = PhotoImage(file="images/image3.png")
sb = Button(root, image=scissors_btn, command=scissors)
sb.pack(side=LEFT, padx=45)


root.mainloop()
