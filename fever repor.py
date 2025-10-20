from tkinter import *
root=Tk()
root.title("Fever Report")
root.geometry("600x600")

first_question_radionButton=StringVar(value=0)

first_question=Label(root, text="Do you have a runny nose?")
first_question.pack()
first_question_1=Radionbutton(root, text="no")
