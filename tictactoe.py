import tkinter
from tkinter import *
from random import choice

def victory():
    for i in range(3):
        if Board[i][0]["text"]==Board[i][1]["text"]==Board[i][2]["text"] != "":
            return True
        if Board[0][i]["text"]==Board[1][i]["text"]==Board[2][i]["text"] != "":
            return True

def onclick(row, col):
    cell = Board[row][col]
    if cell["text"] != "":
        return False
    Board[row][col]["text"] = "x"
    not_selected.remove((row,col))
    usr_vict = victory()
    if usr_vict:
        print("You Won!")
        return True
    
    if not not_selected:
        return False
    
    cpu_row,cpu_col = choice(not_selected)
    cpu_cell = Board[cpu_row][cpu_col]
    cpu_cell["text"] = "O"
    not_selected.remove((cpu_row,cpu_col))
    cpu_vict = victory()
    if cpu_vict:
        print("CPU Won!")
        return True

window = Tk()
# window.geometry("100x100")
window.title("Tic Tac Toe!")

not_selected = []

Board = []
for i in range(3):
    row=[]
    for j in range(3):
        btn = Button(window, bg = "Orange", font = ("Aptos", 75,"bold"), width=5, height=3, command=lambda row = i, column = j:onclick(row,column))
        btn.grid(row=i, column=j)
        row.append(btn)
        not_selected.append((i,j))
    Board.append(row)
    
window.mainloop()